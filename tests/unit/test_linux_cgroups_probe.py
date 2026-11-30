import pytest

from prometheus_pi.profiling.linux_cgroups_probe import (
    counters,
    deltas,
    nearest_p95,
    unified_path,
)


def test_parse_unified_membership_and_counter_delta():
    assert unified_path("0::/user.slice/unit.service\n") == "/user.slice/unit.service"
    first = counters("usage_usec 100\nnr_throttled 2")
    second = counters("usage_usec 300\nnr_throttled 4")
    assert deltas(first, second, first) == {"usage_usec": 200, "nr_throttled": 2}


@pytest.mark.parametrize("entry", ["", "0::relative", "0::/a/../b", "0::/a\n0::/b"])
def test_ambiguous_or_unsafe_cgroup_membership_is_rejected(entry):
    with pytest.raises(ValueError):
        unified_path(entry)


def test_nearest_rank_timing_is_conditional_on_an_observed_interval():
    assert nearest_p95([]) is None
    assert nearest_p95([n * 1_000_000 for n in range(1, 101)]) == 95
