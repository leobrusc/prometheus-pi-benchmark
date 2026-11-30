import io
import json
from threading import Event
from time import perf_counter_ns

import pytest

from prometheus_pi.profiling import reference_service
from prometheus_pi.profiling.reference_workload import arrival_offsets, classify


def test_fixed_output():
    assert reference_service.evaluate("Aa", 1) == reference_service.evaluate("aa", 1)
    assert reference_service.evaluate("abcd", 7) == 7 * reference_service.evaluate("abcd", 1)


def test_invalid_and_expired_request_are_accounted():
    source = io.BytesIO(
        b'{"id":1,"text":[],"deadline_ns":2}\n'
        b'{"id":2,"text":"inert","deadline_ns":0}\n'
        b'{"id":3,"text":"inert","deadline_ns":'
        + str(perf_counter_ns() + 10_000_000_000).encode() + b'}\n',
    )
    sink = io.StringIO()
    reference_service.serve(source, sink, 2, 1)
    results = {row["id"]: row for row in map(json.loads, sink.getvalue().splitlines())}
    assert results[1]["rejection_reason"] == "invalid_input"
    assert results[2]["service_outcome"] == "arrival_timeout"
    assert results[2]["timeout_ns"] == 0
    assert results[3]["service_outcome"] == "completed"
    assert results[3]["queue_entry_ns"] <= results[3]["processing_start_ns"]


def test_queue_timeout():
    record = {}
    reference_service.evaluate_request(record, "text", 0, 1)
    assert record["service_outcome"] == "queue_timeout"
    assert record["timeout_ns"] == 0


@pytest.mark.parametrize("sent,reply,status,expected", [
    (False, None, "driver_queue_full", "driver_queue_full"),
    (False, None, "not_sent", "transport_failed"),
    (True, None, "not_sent", "missing_reply"),
    (True, {"service_outcome": "failed"}, "not_sent", "failed"),
    (True, {"service_outcome": "rejected"}, "not_sent", "rejected"),
    (True, {"service_outcome": "queue_timeout"}, "not_sent", "timeout"),
    (True, {"service_outcome": "completed", "response_completion_ns": 10}, "not_sent", "timely"),
    (True, {"service_outcome": "completed", "response_completion_ns": 11}, "not_sent", "late"),
])
def test_terminal_accounting(sent, reply, status, expected):
    assert classify(sent, reply, 10, status) == expected


def test_paired_arrival_count_and_seed():
    steady = arrival_offsets(50, 2, 42, False)
    bursty = arrival_offsets(50, 2, 42, True)
    assert len(steady) == len(bursty) == 100
    assert steady != bursty and steady == arrival_offsets(50, 2, 42, False)
    assert max(steady + bursty) < 2_000_000_000

def test_bounded_queue_rejects_and_worker_failure_is_reported(monkeypatch):
    started, release = Event(), Event()
    deadline = perf_counter_ns() + 30_000_000_000

    def evaluate(text, work):
        if text == "hold":
            started.set()
            assert release.wait(5)
            return 1
        raise MemoryError("synthetic allocation failure")

    monkeypatch.setattr(reference_service, "evaluate", evaluate)

    def frame(request_id, text):
        return json.dumps({"id": request_id, "text": text, "deadline_ns": deadline}).encode()

    class ScriptedInput:
        def __init__(self):
            self.lines = iter((frame(1, "hold"), frame(2, "fail"), frame(3, "full"), b""))
            self.index = 0

        def readline(self, size):
            self.index += 1
            if self.index == 2:
                assert started.wait(5)
            if self.index == 4:
                release.set()
            return next(self.lines)

    sink = io.StringIO()
    reference_service.serve(ScriptedInput(), sink, 1, 1)
    results = {row["id"]: row for row in map(json.loads, sink.getvalue().splitlines())}
    assert results[1]["service_outcome"] == "completed"
    assert results[2]["service_outcome"] == "failed"
    assert results[3]["service_outcome"] == "rejected"
    assert results[3]["rejection_reason"] == "queue_full"
    assert results[3]["admission_ns"] is None
