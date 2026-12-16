"""Print the bill, then the bill after each change. Run: python report.py"""
from collections import defaultdict

from lab_costs import costs
from usage import load

PARTS = ["input", "cache_write", "cache_read", "output"]


def show(title, requests):
    table = defaultdict(lambda: dict.fromkeys(PARTS, 0.0))
    for request in requests:
        for part, dollars in costs.cost(request).items():
            table[request.workload][part] += dollars
    print(f"\n{title}")
    print(f"{'workload':<10}" + "".join(f"{p:>13}" for p in PARTS) + f"{'total':>10}")
    for workload, row in sorted(table.items()):
        print(f"{workload:<10}" + "".join(f"{row[p]:>13.2f}" for p in PARTS) + f"{sum(row.values()):>10.2f}")
    total = sum(sum(row.values()) for row in table.values())
    print(f"{'ALL':<10}{'':>52}{total:>10.2f}")
    return total


log = load()
work = defaultdict(list)
for request in log:
    work[request.workload].append(request)

before = show("TODAY (US dollars)", log)
print("\nBiggest driver:", *costs.biggest_driver(log))
thinking = sum(r.thinking_tokens for r in work["reports"]) / sum(r.output_tokens for r in work["reports"])
print(f"Share of report output spent on thinking: {thinking:.0%}")

work["helpdesk"] = costs.with_caching(work["helpdesk"], 12_000)
work["tagging"] = costs.with_batching(work["tagging"])
work["reports"] = costs.with_less_thinking(work["reports"], keep=0.5)
after = show("AFTER ALL THREE CHANGES", [r for group in work.values() for r in group])
print(f"\nSaving: {1 - after / before:.0%}")
