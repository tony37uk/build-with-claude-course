"""Shared pieces for the lab: the usage log and the price list. Do not edit."""
import csv
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path


@dataclass(frozen=True)
class Request:
    time: datetime
    workload: str
    model: str
    input_tokens: int          # input that was neither read from nor written to a cache
    cache_write_tokens: int    # written with the 5-minute lifetime
    cache_read_tokens: int
    output_tokens: int         # includes the thinking tokens
    thinking_tokens: int
    batch: bool


# US dollars per million tokens, checked 16 December 2026.
# https://platform.claude.com/docs/en/about-claude/pricing
PRICES = {
    "claude-opus-5-5": {"input": 4.00, "cache_write": 5.00, "cache_read": 0.20, "output": 20.00},
    "claude-sonnet-5-5": {"input": 2.00, "cache_write": 2.50, "cache_read": 0.10, "output": 10.00},
}
BATCH_DISCOUNT = 0.5
MINIMUM_CACHEABLE_TOKENS = 512


def load(path=Path(__file__).with_name("usage.csv")):
    with open(path, newline="") as file:
        return [
            Request(
                time=datetime.fromisoformat(row["time"]),
                workload=row["workload"],
                model=row["model"],
                input_tokens=int(row["input_tokens"]),
                cache_write_tokens=int(row["cache_write_tokens"]),
                cache_read_tokens=int(row["cache_read_tokens"]),
                output_tokens=int(row["output_tokens"]),
                thinking_tokens=int(row["thinking_tokens"]),
                batch=row["batch"] == "yes",
            )
            for row in csv.DictReader(file)
        ]
