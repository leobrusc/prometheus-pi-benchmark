"""Open-arrival driver for the local synthetic reference instrument."""

import json
import queue
import random  # Deterministic simulation only.
import subprocess  # nosec B404
import sys
import threading
from pathlib import Path
from time import perf_counter_ns, sleep

import psutil

from prometheus_pi.profiling.reference_service import FIELDS


def arrival_offsets(rate, seconds, seed, bursty):
    rng = random.Random(seed)  # nosec B311
    offsets = []
    for _ in range(rate * seconds):
        point = rng.random() * seconds
        if bursty:
            cycle, step = divmod(point, 2)
            step = step / 3 if step < 1.5 else 0.5 + (step - 1.5) * 3
            point = cycle * 2 + step
        offsets.append(round(point * 1_000_000_000))
    return sorted(offsets)


def classify(sent, reply, deadline_ns, transport_status):
    """Return one terminal disposition for an intended arrival."""
    if not sent:
        return "transport_failed" if transport_status == "not_sent" else transport_status
    if reply is None:
        return "missing_reply"
    if reply["service_outcome"] == "rejected":
        return "rejected"
    if reply["service_outcome"] in {"queue_timeout", "arrival_timeout"}:
        return "timeout"
    if reply["service_outcome"] != "completed":
        return "failed"
    return "timely" if reply["response_completion_ns"] <= deadline_ns else "late"


def collect_replies(stream, replies, ready):
    ready.put(stream.readline().strip().decode("ascii", errors="replace"))
    for line in stream:
        completed = perf_counter_ns()
        try:
            record = json.loads(line)
        except ValueError:
            continue
        record["response_completion_ns"] = completed
        replies[record["id"]] = record


def send_requests(stream, outbound, sent):
    while (item := outbound.get()) is not None:
        request_id, frame = item
        try:
            sent[request_id] = perf_counter_ns()
            stream.write(frame)
            stream.flush()
        except OSError:
            sent.pop(request_id, None)
            return


def run_session(
    rate, seconds, seed, bursty, job=None, worker_cores=None, work=600, deadline_ms=10,
):
    if seconds < 2 or seconds % 2 or rate < 1:
        raise ValueError("use positive rates and whole two-second cycles")
    if deadline_ms < 1:
        raise ValueError("deadline must be positive")
    deadline_delta = deadline_ms * 1_000_000
    offsets = arrival_offsets(rate, seconds, seed, bursty)
    payload_rng = random.Random(seed + 1000)  # nosec B311
    payloads = ["xYz 123 " * payload_rng.choice((8, 32, 128)) for _ in offsets]
    timeline = [(i, offset, text) for i, (offset, text) in enumerate(zip(offsets, payloads))]
    warm = [(len(offsets) + i, i * 20_000_000) for i in range(10)]
    replies, sent, telemetry = {}, {}, []
    outbound = queue.Queue(maxsize=64)
    ready = queue.Queue()
    # The Windows venv redirector can place its interpreter in a nested job.
    # This stdlib-only instrument uses the same base CPython without site imports.
    service = Path(__file__).with_name("reference_service.py")
    proc = subprocess.Popen(  # nosec B603
        [sys._base_executable, "-I", "-S", str(service), "--work", str(work)],
        stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
    )
    reader = threading.Thread(target=collect_replies, args=(proc.stdout, replies, ready))
    writer = threading.Thread(target=send_requests, args=(proc.stdin, outbound, sent))
    reader.start()
    writer.start()
    try:
        kind, _, pid = ready.get(timeout=3).partition(" ")
        if kind != "ready" or not pid.isdecimal():
            raise RuntimeError("reference process did not start")
        observer = psutil.Process(int(pid))
        if observer.pid != proc.pid and proc.pid not in {p.pid for p in observer.parents()}:
            raise RuntimeError("reference worker is outside the launcher's process tree")
        if job is not None:
            job.attach(observer.pid)
        if worker_cores is not None:
            observer.cpu_affinity(worker_cores)
        affinity = observer.cpu_affinity()
        start = perf_counter_ns() + 30_000_000
        for request_id, offset in warm:
            submit(start + offset, request_id, "synthetic warmup", outbound, deadline_delta)
        sleep(0.05)
        start = perf_counter_ns() + 20_000_000
        cpu_start = observer.cpu_times()
        for request_id, offset, text in timeline:
            scheduled = start + offset
            status, dispatched = submit(scheduled, request_id, text, outbound, deadline_delta)
            telemetry.append((request_id, scheduled, status, dispatched))
        wait_until(start + seconds * 1_000_000_000)
        sleep(0.05)
        try:
            memory = observer.memory_info()
            cpu_end = observer.cpu_times()
        except psutil.NoSuchProcess:
            memory = cpu_end = None
    finally:
        if writer.is_alive():
            try:
                outbound.put(None, timeout=0.2)
            except queue.Full:
                proc.kill()
        writer.join(timeout=2)
        if writer.is_alive():
            proc.kill()
            writer.join(timeout=2)
        proc.stdin.close()
        try:
            proc.wait(timeout=2)
        except subprocess.TimeoutExpired:
            proc.kill()
            proc.wait(timeout=2)
        reader.join(timeout=2)
        proc.stdout.close()
    records = []
    for request_id, scheduled, status, dispatched in telemetry:
        deadline = scheduled + deadline_delta
        reply = replies.get(request_id)
        outcome = classify(request_id in sent, reply, deadline, status)
        record = {**FIELDS, "response_completion_ns": None, **(reply or {}),
                  "id": request_id, "scheduled_ns": scheduled,
                  "dispatch_ns": dispatched, "pipe_write_start_ns": sent.get(request_id),
                  "deadline_ns": deadline, "outcome": outcome}
        if outcome in {"late", "timeout", "missing_reply"}:
            record["timeout_ns"] = deadline
        records.append(record)
    return records, {
        "worker_affinity": affinity,
        "cpu_seconds": (
            None if cpu_end is None else
            (cpu_end.user + cpu_end.system) - (cpu_start.user + cpu_start.system)
        ),
        "peak_working_set_bytes": getattr(memory, "peak_wset", None),
        "rss_snapshot_bytes": getattr(memory, "rss", None),
        "private_snapshot_bytes": getattr(memory, "private", None),
    }


def wait_until(target):
    while (remaining := target - perf_counter_ns()) > 0:
        if remaining > 1_500_000:
            sleep((remaining - 800_000) / 1_000_000_000)


def submit(scheduled, request_id, text, outbound, deadline_delta):
    frame = (json.dumps({"id": request_id, "text": text,
                         "deadline_ns": scheduled + deadline_delta}) + "\n").encode()
    wait_until(scheduled)
    dispatched = perf_counter_ns()
    try:
        outbound.put_nowait((request_id, frame))
    except queue.Full:
        return "driver_queue_full", dispatched
    return "not_sent", dispatched
