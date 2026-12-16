"""Run `pytest` to test your evaluate.py, or `LAB=solution pytest` for the answer."""
import pytest

from data import judged, results
from lab_evaluate import lab


def rows(*groups):
    """Each group is (topic, version, passes, fails)."""
    return [
        {"case": f"{topic}-{n}", "topic": topic, "version": version, "run": "1", "verdict": verdict}
        for topic, version, passes, fails in groups
        for n, verdict in enumerate(["pass"] * passes + ["fail"] * fails)
    ]


# --- Part 1: checks and rates --------------------------------------------------------

def test_01_checks_what_must_be_true():
    reply = "You can return it within 30 DAYS."
    assert lab.check_reply(reply, must_include=["30 days"], must_not_include=["60 days"], max_words=10) == []


def test_02_reports_every_problem():
    problems = lab.check_reply(
        "We guarantee a refund in all cases.",
        must_include=["30 days", "receipt"], must_not_include=["guarantee"], max_words=5,
    )
    assert len(problems) == 4
    assert any("receipt" in p for p in problems), "say what was wrong"


def test_03_pass_rate():
    assert lab.pass_rate(rows(("a", "new", 3, 1))) == 0.75


def test_04_no_results_is_not_a_perfect_score():
    with pytest.raises(ValueError):
        lab.pass_rate([])


def test_05_unsteady_cases():
    runs = [
        {"case": case, "verdict": verdict}
        for case, verdicts in {"b": "PF", "a": "FP", "c": "PP", "d": "FF"}.items()
        for verdict in ({"P": "pass", "F": "fail"}[v] for v in verdicts)
    ]
    assert lab.unsteady_cases(runs) == ["a", "b"]


# --- Part 2: can we trust the judge? ---------------------------------------------------

def test_06_judge_report():
    pairs = [("pass", "pass")] * 6 + [("pass", "fail")] * 2 + [("fail", "fail")] + [("fail", "pass")]
    report = lab.judge_report([{"person": p, "judge": j} for p, j in pairs])
    assert report == {"agrees": 0.7, "catches": 0.5, "wrongly_fails": 0.25}


def test_07_a_judge_that_passes_everything():
    pairs = [("pass", "pass")] * 9 + [("fail", "pass")]
    report = lab.judge_report([{"person": p, "judge": j} for p, j in pairs])
    assert report["agrees"] == 0.9 and report["catches"] == 0


def test_08_the_real_judge_misses_most_bad_replies():
    report = lab.judge_report(judged())
    assert report["agrees"] == pytest.approx(0.79)
    assert report["catches"] == pytest.approx(0.40)


# --- Part 3: should we release? ----------------------------------------------------------

def test_09_compare_by_topic():
    change = lab.compare(rows(("a", "old", 8, 2), ("a", "new", 9, 1), ("b", "old", 10, 0), ("b", "new", 5, 5)))
    assert change == pytest.approx({"a": 0.1, "b": -0.5, "ALL": -0.2})


def test_10_release_when_everything_is_good():
    assert lab.decide(rows(("a", "old", 8, 2), ("a", "new", 10, 0))) == ("release", [])


def test_11_hold_when_below_the_target():
    decision, reasons = lab.decide(rows(("a", "old", 5, 5), ("a", "new", 8, 2)))
    assert decision == "hold" and len(reasons) == 1


def test_12_a_better_average_can_hide_a_problem():
    change = lab.compare(results())
    assert change["ALL"] > 0, "the new version looks better overall"
    decision, reasons = lab.decide(results())
    assert decision == "hold"
    assert len(reasons) == 1 and "refunds" in reasons[0]
