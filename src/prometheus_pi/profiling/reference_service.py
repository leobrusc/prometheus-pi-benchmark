"""Local synthetic reference service for infrastructure qualification."""

import argparse
import json
import os
import queue
import sys
import threading
from time import perf_counter_ns

MAX_FRAME_BYTES = 8192
MAX_TEXT_LENGTH = 2048
FIELDS = {
    "arrival_ns": None,
    "admission_ns": None,
    "queue_entry_ns": None,
    "processing_start_ns": None,
    "processing_completion_ns": None,
    "response_send_ns": None,
    "timeout_ns": None,
    "rejection_reason": None,
    "service_outcome": None,
}


def evaluate(text, work):
    """Evaluate a fixed, synthetic linear transformation without learned parameters."""
    bins = [0] * 32
    for char in text.casefold():
        bins[ord(char) % len(bins)] += 1
    score = 0
    for _ in range(work):
        score += sum((i - 16) * count for i, count in enumerate(bins))
    return score


def evaluate_request(record, text, deadline_ns, work):
    record["processing_start_ns"] = perf_counter_ns()
    if record["processing_start_ns"] >= deadline_ns:
        record["timeout_ns"] = deadline_ns
        record["service_outcome"] = "queue_timeout"
        return
    record["score"] = evaluate(text, work)
    record["processing_completion_ns"] = perf_counter_ns()
    record["service_outcome"] = "completed"


def serve(source, sink, queue_size, work):
    pending = queue.Queue(maxsize=queue_size)
    output_lock = threading.Lock()

    def emit(record):
        with output_lock:
            record["response_send_ns"] = perf_counter_ns()
            sink.write(json.dumps(record) + "\n")
            sink.flush()

    def process():
        while (item := pending.get()) is not None:
            record, text, deadline = item
            try:
                evaluate_request(record, text, deadline, work)
            except (MemoryError, ArithmeticError):
                record["service_outcome"] = "failed"
            emit(record)

    worker = threading.Thread(target=process)
    worker.start()
    try:
        while (frame := source.readline(MAX_FRAME_BYTES + 1)):
            arrival = perf_counter_ns()
            record = {**FIELDS, "arrival_ns": arrival, "id": None}
            if len(frame) > MAX_FRAME_BYTES:
                while frame and not frame.endswith(b"\n"):
                    frame = source.readline(MAX_FRAME_BYTES + 1)
                record.update(service_outcome="rejected", rejection_reason="frame_size")
                emit(record)
                continue
            try:
                req = json.loads(frame)
                request_id = req["id"]
                if type(request_id) is not int or request_id < 0:
                    raise ValueError("invalid identifier")
                record["id"] = request_id
                text, deadline = req["text"], req["deadline_ns"]
                if not isinstance(text, str) or len(text) > MAX_TEXT_LENGTH:
                    raise ValueError("invalid text")
                if type(deadline) is not int or deadline < 0:
                    raise ValueError("invalid deadline")
            except (KeyError, TypeError, ValueError):
                record.update(service_outcome="rejected", rejection_reason="invalid_input")
                emit(record)
                continue
            if arrival >= deadline:
                record.update(service_outcome="arrival_timeout", timeout_ns=deadline)
                emit(record)
                continue
            try:
                record["admission_ns"] = record["queue_entry_ns"] = perf_counter_ns()
                pending.put_nowait((record, text, deadline))
            except queue.Full:
                record.update(
                    admission_ns=None, queue_entry_ns=None,
                    service_outcome="rejected", rejection_reason="queue_full",
                )
                emit(record)
    finally:
        pending.put(None)
        worker.join()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--queue-size", type=int, default=8)
    parser.add_argument("--work", type=int, default=400)
    args = parser.parse_args()
    if not 1 <= args.queue_size <= 256 or not 1 <= args.work <= 100_000:
        parser.error("queue size or processing cost outside qualification bounds")
    print(f"ready {os.getpid()}", flush=True)
    serve(sys.stdin.buffer, sys.stdout, args.queue_size, args.work)


if __name__ == "__main__":
    main()
