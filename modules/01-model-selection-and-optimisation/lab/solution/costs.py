"""Module 1 lab: one good solution. Try the lab before reading this."""
from collections import Counter
from dataclasses import replace
from datetime import timedelta

from usage import BATCH_DISCOUNT, MINIMUM_CACHEABLE_TOKENS, PRICES


def cost(request):
    """Return the dollar cost of one request, split into its four parts."""
    price = PRICES[request.model]
    discount = BATCH_DISCOUNT if request.batch else 1
    tokens = {
        "input": request.input_tokens,
        "cache_write": request.cache_write_tokens,
        "cache_read": request.cache_read_tokens,
        "output": request.output_tokens,  # already includes thinking
    }
    return {part: n * price[part] / 1_000_000 * discount for part, n in tokens.items()}


def biggest_driver(requests):
    """Return the (workload, part) that costs the most in total."""
    totals = Counter()
    for request in requests:
        for part, dollars in cost(request).items():
            totals[request.workload, part] += dollars
    return totals.most_common(1)[0][0]


def with_caching(requests, prefix_tokens, lifetime=timedelta(minutes=5)):
    """Estimate the same requests with their first prefix_tokens cached."""
    if prefix_tokens < MINIMUM_CACHEABLE_TOKENS:
        return list(requests)  # too short: the API ignores the marker, with no error

    changed = []
    last_used = None
    for request in sorted(requests, key=lambda r: r.time):
        hit = last_used is not None and request.time - last_used <= lifetime
        part = "cache_read_tokens" if hit else "cache_write_tokens"
        changed.append(replace(
            request,
            input_tokens=request.input_tokens - prefix_tokens,
            **{part: getattr(request, part) + prefix_tokens},
        ))
        last_used = request.time  # a read restarts the clock, just as a write does
    return changed


def with_batching(requests):
    """Return the same requests, sent through the Message Batches API."""
    return [replace(request, batch=True) for request in requests]


def with_less_thinking(requests, keep):
    """Return the same requests with only a share of the thinking tokens."""
    changed = []
    for request in requests:
        kept = round(request.thinking_tokens * keep)
        saved = request.thinking_tokens - kept
        changed.append(replace(
            request, thinking_tokens=kept, output_tokens=request.output_tokens - saved
        ))
    return changed
