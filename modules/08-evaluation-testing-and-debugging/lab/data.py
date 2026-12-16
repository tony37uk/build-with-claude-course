"""Loads the lab's results. Invented for this lab. Do not edit."""
import csv
from pathlib import Path


def load(name):
    with open(Path(__file__).with_name(name), newline="") as file:
        return list(csv.DictReader(file))


def results():
    """Rows with case, topic, version ("old" or "new"), run and verdict ("pass" or "fail")."""
    return load("results.csv")


def judged():
    """Rows with reply, person and judge. The last two are each "pass" or "fail"."""
    return load("judge.csv")
