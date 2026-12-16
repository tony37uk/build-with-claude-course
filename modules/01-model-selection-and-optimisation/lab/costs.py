"""Module 1 lab: find what is driving the bill, then estimate the savings.

Fill in the five functions. Run `pytest` to check them, and `python report.py`
to see the results. See README.md for the brief.
"""
from dataclasses import replace
from datetime import timedelta

from usage import BATCH_DISCOUNT, MINIMUM_CACHEABLE_TOKENS, PRICES


def cost(request):
    """Return the dollar cost of one request, split into its four parts:

    {"input": ..., "cache_write": ..., "cache_read": ..., "output": ...}
    """
    raise NotImplementedError


def biggest_driver(requests):
    """Return the (workload, part) that costs the most in total.

    For example ("tagging", "output").
    """
    raise NotImplementedError


def with_caching(requests, prefix_tokens, lifetime=timedelta(minutes=5)):
    """Estimate the same requests with their first prefix_tokens cached.

    Assume every request starts with the same prefix. Return new requests,
    moving prefix tokens from input to cache_write or cache_read.
    """
    raise NotImplementedError


def with_batching(requests):
    """Return the same requests, sent through the Message Batches API."""
    raise NotImplementedError


def with_less_thinking(requests, keep):
    """Return the same requests with only a share of the thinking tokens.

    keep=0.5 halves the thinking and leaves the visible answer alone.
    """
    raise NotImplementedError
