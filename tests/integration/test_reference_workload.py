from prometheus_pi.profiling.reference_workload import run_session


def test_process_replay_accounts_for_all_arrivals():
    rows, measurements = run_session(12, 2, seed=42, bursty=False, work=10, deadline_ms=1000)
    assert len(rows) == 24
    assert {r["id"] for r in rows} == set(range(24))
    assert any(r["outcome"] == "timely" for r in rows)
    assert all(r["dispatch_ns"] >= r["scheduled_ns"] for r in rows)
    assert all(
        r["processing_completion_ns"] <= r["response_completion_ns"]
        for r in rows if r["outcome"] == "timely"
    )
    assert measurements["rss_snapshot_bytes"] > 0
