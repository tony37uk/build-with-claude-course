"""Module 8 lab: decide whether a new version is ready, using evidence.

Fill in the six functions. Run `pytest` to check them, and `python report.py`
to see the results. See README.md.
"""


def check_reply(reply, *, must_include=(), must_not_include=(), max_words=None):
    """Return a list of problems with a reply. An empty list means it passed."""
    raise NotImplementedError


def pass_rate(rows):
    """Return the share of rows whose verdict is "pass", from 0 to 1."""
    raise NotImplementedError


def unsteady_cases(rows):
    """Return the sorted names of cases that passed on some runs and failed on others."""
    raise NotImplementedError


def judge_report(rows):
    """Compare a judge with people. Return three shares, from 0 to 1:

    {"agrees":   how often the judge and the person gave the same verdict,
     "catches":  of the replies a person failed, how many the judge failed too,
     "wrongly_fails": of the replies a person passed, how many the judge failed}
    """
    raise NotImplementedError


def compare(rows):
    """Return {topic: new rate minus old rate}, with "ALL" for every topic together."""
    raise NotImplementedError


def decide(rows, *, target=0.85, worst_drop=0.05):
    """Return ("release", []) or ("hold", [reasons])."""
    raise NotImplementedError
