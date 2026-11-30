"""Bounded cgroups v2 controls for PROMETHEUS infrastructure qualification."""

import argparse
import json
import multiprocessing as mp
import os
import time
from pathlib import Path

ROOT = Path("/sys/fs/cgroup")
MIB = 1024**2
PERIOD = 0.05


def unified_path(text):
    records = [line[3:] for line in text.splitlines() if line.startswith("0::")]
    if len(records) != 1 or not records[0].startswith("/") or ".." in Path(records[0]).parts:
        raise ValueError("expected one absolute unified cgroup entry")
    return records[0]


def read(group, name):
    p = group / name
    return p.read_text(encoding="ascii").strip() if p.is_file() else None


def counters(text):
    return {k: int(v) for k, v in (line.split() for line in text.splitlines())}


def deltas(before, after, keys):
    return {k: after[k] - before[k] for k in keys}


def controller_chain(group):
    return [
        {name: read(path, name) for name in ("cpu.max", "memory.max", "memory.swap.max")}
        for path in (group, *group.parents) if path == ROOT or ROOT in path.parents
    ]


def guarded_group():
    group = ROOT / unified_path(Path("/proc/self/cgroup").read_text()).lstrip("/")
    if not group.name.startswith("prometheus-iq02-") or not group.name.endswith(".service"):
        raise RuntimeError("expected a disposable PROMETHEUS service")
    if read(group, "memory.max") != str(512 * MIB) or read(group, "memory.swap.max") != "0":
        raise RuntimeError("expected bounded memory and no group swap")
    if read(group, "pids.max") != "16":
        raise RuntimeError("expected a bounded task count")
    if set((read(group, "cgroup.procs") or "").split()) != {str(os.getpid())}:
        raise RuntimeError("unexpected process in candidate unit")
    return group


def cpu_worker(start, stop):
    time.sleep(max(0.0, start - time.monotonic()))
    while time.monotonic() < stop:
        for _ in range(1000):
            _ = 83 * 71


def reap(workers):
    for worker in workers:
        worker.join(0.5)
        if worker.is_alive():
            worker.terminate()
            worker.join(1)
        if worker.is_alive():
            worker.kill()
            worker.join(1)


def cpu_probe(group):
    nominal = read(group, "cpu.max")
    if nominal not in {"200000 100000", "max 100000"}:
        raise RuntimeError(f"unexpected CPU setting {nominal}")
    start = time.monotonic() + 1
    workers = [mp.Process(target=cpu_worker, args=(start, start + 32)) for _ in range(4)]
    active = []
    try:
        for worker in workers:
            worker.start()
            active.append(worker)
        time.sleep(max(0, start + 1 - time.monotonic()))
        members = set((read(group, "cgroup.procs") or "").split())
        if members != {str(os.getpid()), *(str(p.pid) for p in active)}:
            raise RuntimeError("unexpected CPU trial process membership")
        first = time.monotonic()
        before = counters(read(group, "cpu.stat"))
        pressure_before = read(group, "cpu.pressure")
        time.sleep(max(0, first + 30 - time.monotonic()))
        after = counters(read(group, "cpu.stat"))
        elapsed = time.monotonic() - first
        observed = deltas(before, after, ("usage_usec", "nr_periods", "nr_throttled",
                                          "throttled_usec"))
        return {
            "cpu_max": nominal, "elapsed_seconds": elapsed,
            "cpu_seconds_per_second": observed["usage_usec"] / 1e6 / elapsed,
            "cpu_stat_delta": observed, "pressure_before": pressure_before,
            "pressure_after": read(group, "cpu.pressure"),
            "members_during_window": len(members), "workers": len(active),
            "affinity_count": len(os.sched_getaffinity(0)),
            "cpuset_effective": read(group, "cpuset.cpus.effective"),
            "effective_chain": controller_chain(group),
        }
    finally:
        reap(active)


def resident(pid):
    status = Path(f"/proc/{pid}/status")
    rollup = Path(f"/proc/{pid}/smaps_rollup")
    observed = {}
    for key, path in (("VmRSS", status), ("VmHWM", status), ("Pss", rollup)):
        try:
            for line in path.read_text().splitlines():
                if line.startswith(f"{key}:"):
                    observed[key] = int(line.split()[1]) * 1024
                    break
        except OSError:
            continue
    return observed


def memory_sample(group):
    samples = [resident(pid) for pid in (read(group, "cgroup.procs") or "").split()]
    return {
        "members": len(samples),
        "rss_sum": sum(s["VmRSS"] for s in samples) if all("VmRSS" in s for s in samples) else None,
        "pss_sum": sum(s["Pss"] for s in samples) if all("Pss" in s for s in samples) else None,
        "memory_current": int(read(group, "memory.current")),
        "memory_peak": read(group, "memory.peak"),
        "swap_current": int(read(group, "memory.swap.current")),
        "memory_stat": counters(read(group, "memory.stat")),
    }


def touched_worker(channel, steps):
    held = []
    with channel:
        for amount in steps:
            if channel.recv() != "allocate":
                return
            pages = bytearray(amount * MIB)
            for index in range(0, len(pages), 4096):
                pages[index] = 1
            held.append(pages)
            channel.send(amount)
        channel.recv()


def memory_probe(group, over):
    baseline = memory_sample(group)
    if baseline["memory_current"] > 64 * MIB:
        raise RuntimeError("unexpected baseline memory charge")
    before = counters(read(group, "memory.events"))
    parent, child = mp.Pipe()
    steps = [64, 64, 64, 64, 64, 64, 64, 48, 48] if over else [64, 64]
    worker = mp.Process(target=touched_worker, args=(child, steps))
    worker.start()
    child.close()
    samples = []
    reached = 0
    with parent:
        try:
            for amount in steps:
                parent.send("allocate")
                deadline = time.monotonic() + 2
                while not parent.poll(PERIOD) and time.monotonic() < deadline:
                    samples.append(memory_sample(group))
                if not parent.poll():
                    raise TimeoutError("allocation observation watchdog expired")
                try:
                    reached += parent.recv()
                except EOFError:
                    break
                samples.append(memory_sample(group))
            if worker.is_alive():
                try:
                    parent.send("stop")
                except (BrokenPipeError, ConnectionResetError):
                    pass
        finally:
            reap([worker])
    after = counters(read(group, "memory.events"))
    representative = max(samples, key=lambda s: s["memory_current"]) if samples else baseline
    return {
        "mode": "over" if over else "below", "requested_mib": sum(steps),
        "acknowledged_mib": reached, "worker_exit": worker.exitcode,
        "events_delta": deltas(before, after, before.keys()),
        "sample_interval_seconds": PERIOD, "baseline": baseline,
        "representative": representative, "final": memory_sample(group),
        "samples": len(samples), "effective_chain": controller_chain(group),
    }


def nearest_p95(values):
    if not values:
        return None
    index = (95 * len(values) + 99) // 100 - 1
    return sorted(values)[index] / 1e6


def summarize_service(records):
    counts = {}
    intervals = {"driver": [], "arrival": [], "queue": [], "service": [], "e2e_completed": []}
    ids = set()
    for item in records:
        key = item["outcome"]
        counts[key] = counts.get(key, 0) + 1
        if item["id"] in ids:
            raise ValueError("duplicate intended request")
        ids.add(item["id"])
        scheduled = item["scheduled_ns"]
        for label, start, end in (
            ("driver", scheduled, item["dispatch_ns"]),
            ("arrival", scheduled, item["arrival_ns"]),
            ("queue", item["queue_entry_ns"], item["processing_start_ns"]),
            ("service", item["processing_start_ns"], item["processing_completion_ns"]),
            ("e2e_completed", scheduled,
             item["response_completion_ns"] if item["processing_completion_ns"] else None),
        ):
            if start is not None and end is not None:
                if end < start:
                    raise ValueError(f"nonmonotonic {label} interval")
                intervals[label].append(end - start)
    return {
        "outcomes": counts, "intended": len(records),
        "arrivals": sum(item["arrival_ns"] is not None for item in records),
        "admitted": sum(item["admission_ns"] is not None for item in records),
        "completed": sum(item["processing_completion_ns"] is not None for item in records),
        "successful": sum(counts.get(status, 0) for status in ("timely", "late")),
        "p95_ms": {label: nearest_p95(values) for label, values in intervals.items()},
    }


def service_probe(group, seed, bursty, light):
    from prometheus_pi.profiling.reference_workload import run_session

    if read(group, "cpu.max") != "200000 100000":
        raise RuntimeError("unexpected service CPU setting")
    if light and bursty:
        raise ValueError("light controls use stationary arrivals")
    rate, work = (light, 1) if light else (180, 1500)
    first = time.monotonic()
    initial = counters(read(group, "cpu.stat"))
    records, worker = run_session(rate, 2, seed, bursty, work=work, deadline_ms=10)
    final = counters(read(group, "cpu.stat"))
    result = summarize_service(records)
    if result["intended"] != rate * 2:
        raise RuntimeError("incomplete intended request ledger")
    return {
        **result, "rate": rate, "work": work, "seed": seed, "bursty": bursty,
        "wall_seconds": time.monotonic() - first,
        "group_cpu_delta": deltas(initial, final, ("usage_usec", "nr_throttled",
                                                  "throttled_usec")),
        "group_peak_bytes": read(group, "memory.peak"), "worker": worker,
    }


def main():
    args = argparse.ArgumentParser(description=__doc__)
    args.add_argument("mode", choices=("cpu", "memory-below", "memory-over", "service"))
    args.add_argument("--seed", type=int, default=411)
    args.add_argument("--bursty", action="store_true")
    args.add_argument("--light", choices=(180, 540), type=int)
    opts = args.parse_args()
    group = guarded_group()
    if opts.mode == "cpu":
        result = cpu_probe(group)
    elif opts.mode == "service":
        result = service_probe(group, opts.seed, opts.bursty, opts.light)
    else:
        result = memory_probe(group, opts.mode == "memory-over")
    result["remaining_group_processes"] = len((read(group, "cgroup.procs") or "").split())
    print(json.dumps(result, sort_keys=True))


if __name__ == "__main__":
    main()
