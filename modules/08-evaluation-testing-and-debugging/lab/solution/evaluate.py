"""Module 8 lab: one good solution. Try the lab before reading this."""
from collections import defaultdict


def check_reply(reply, *, must_include=(), must_not_include=(), max_words=None):
    """Return a list of problems with a reply. An empty list means it passed."""
    text = reply.lower()
    problems = [f"missing: {item}" for item in must_include if item.lower() not in text]
    problems += [f"should not say: {item}" for item in must_not_include if item.lower() in text]
    if max_words is not None and len(reply.split()) > max_words:
        problems.append(f"too long: {len(reply.split())} words, limit {max_words}")
    return problems


def pass_rate(rows):
    """Return the share of rows whose verdict is "pass", from 0 to 1."""
    if not rows:
        raise ValueError("there are no results to measure")
    return sum(row["verdict"] == "pass" for row in rows) / len(rows)


def unsteady_cases(rows):
    """Return the sorted names of cases that passed on some runs and failed on others."""
    verdicts = defaultdict(set)
    for row in rows:
        verdicts[row["case"]].add(row["verdict"])
    return sorted(case for case, seen in verdicts.items() if len(seen) > 1)


def judge_report(rows):
    """Compare a judge with people."""
    def share_failed(group):
        return sum(row["judge"] == "fail" for row in group) / len(group)

    return {
        "agrees": sum(row["judge"] == row["person"] for row in rows) / len(rows),
        "catches": share_failed([row for row in rows if row["person"] == "fail"]),
        "wrongly_fails": share_failed([row for row in rows if row["person"] == "pass"]),
    }


def _by_version(rows, version):
    return [row for row in rows if row["version"] == version]


def compare(rows):
    """Return {topic: new rate minus old rate}, with "ALL" for every topic together."""
    groups = {topic: [r for r in rows if r["topic"] == topic] for topic in {r["topic"] for r in rows}}
    groups["ALL"] = rows
    return {
        name: pass_rate(_by_version(group, "new")) - pass_rate(_by_version(group, "old"))
        for name, group in groups.items()
    }


def decide(rows, *, target=0.85, worst_drop=0.05):
    """Return ("release", []) or ("hold", [reasons])."""
    reasons = []
    overall = pass_rate(_by_version(rows, "new"))
    if overall < target:
        reasons.append(f"overall: {overall:.0%}, target {target:.0%}")
    for topic, change in sorted(compare(rows).items()):
        if topic != "ALL" and change < -worst_drop:
            reasons.append(f"{topic}: down {-change * 100:.0f} points")
    return ("hold" if reasons else "release"), reasons
