"""Run `pytest` to test your costs.py, or `LAB=solution pytest` for the answer."""
from dataclasses import replace
from datetime import datetime, timedelta

import pytest

from lab_costs import costs
from usage import Request, load

START = datetime(2026, 12, 1, 9, 0)
BASE = Request(START, "demo", "claude-opus-5-5", 10_000, 0, 0, 1_000, 600, False)


def at(*minutes):
    return [replace(BASE, time=START + timedelta(minutes=m)) for m in minutes]


def total(requests):
    return sum(sum(costs.cost(r).values()) for r in requests)


def test_01_cost_of_a_plain_request():
    result = costs.cost(BASE)
    assert result["input"] == pytest.approx(0.04)
    assert result["output"] == pytest.approx(0.02), "output_tokens already includes thinking"
    assert result["cache_write"] == result["cache_read"] == 0


def test_02_cost_of_cached_and_batched_requests():
    cached = replace(BASE, input_tokens=0, cache_write_tokens=10_000, cache_read_tokens=10_000)
    assert costs.cost(cached)["cache_write"] == pytest.approx(0.05)
    assert costs.cost(cached)["cache_read"] == pytest.approx(0.002)
    batched = costs.cost(replace(cached, batch=True))
    assert batched["output"] == pytest.approx(0.01)
    assert batched["cache_write"] == pytest.approx(0.025), "the discount covers every part"


def test_03_biggest_driver_uses_dollars_not_tokens():
    wordy = replace(BASE, workload="wordy", input_tokens=100, output_tokens=3_000)
    assert costs.biggest_driver([BASE, wordy]) == ("wordy", "output")


def test_04_first_request_writes_and_later_ones_read():
    first, second = costs.with_caching(at(0, 2), 8_000)
    assert (first.input_tokens, first.cache_write_tokens, first.cache_read_tokens) == (2_000, 8_000, 0)
    assert (second.input_tokens, second.cache_write_tokens, second.cache_read_tokens) == (2_000, 0, 8_000)


def test_05_each_read_restarts_the_clock():
    result = costs.with_caching(at(0, 4, 8, 12), 8_000)
    assert [r.cache_read_tokens > 0 for r in result] == [False, True, True, True]


def test_06_a_long_gap_means_writing_again():
    result = costs.with_caching(at(0, 2, 10), 8_000)
    assert [r.cache_write_tokens > 0 for r in result] == [True, False, True]


def test_07_short_prefixes_are_not_cached():
    assert costs.with_caching(at(0, 1), 400) == at(0, 1)


def test_08_caching_once_costs_more():
    assert total(costs.with_caching(at(0), 8_000)) > total(at(0))


def test_09_batching_halves_the_price():
    assert total(costs.with_batching(at(0, 1))) == pytest.approx(total(at(0, 1)) / 2)


def test_10_less_thinking_keeps_the_answer():
    [result] = costs.with_less_thinking([BASE], keep=0.5)
    assert result.thinking_tokens == 300
    assert result.output_tokens == 700, "the 400 visible tokens should remain"


def test_11_the_whole_plan_halves_the_bill():
    log = load()
    assert costs.biggest_driver(log) == ("helpdesk", "input")
    work = {name: [r for r in log if r.workload == name] for name in ("helpdesk", "tagging", "reports")}
    after = (
        costs.with_caching(work["helpdesk"], 12_000)
        + costs.with_batching(work["tagging"])
        + costs.with_less_thinking(work["reports"], keep=0.5)
    )
    assert total(after) < total(log) / 2
