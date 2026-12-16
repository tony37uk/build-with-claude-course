"""Print the evaluation report. Run: python report.py"""
from data import judged, results
from lab_evaluate import lab

rows = results()
print(f"{'topic':<16}{'old':>8}{'new':>8}{'change':>9}")
for topic, change in sorted(lab.compare(rows).items()):
    group = [r for r in rows if topic in ("ALL", r["topic"])]
    old, new = (lab.pass_rate([r for r in group if r["version"] == v]) for v in ("old", "new"))
    print(f"{topic:<16}{old:>8.0%}{new:>8.0%}{change * 100:>+8.0f}")

new_rows = [r for r in rows if r["version"] == "new"]
unsteady = lab.unsteady_cases(new_rows)
print(f"\nUnsteady cases in the new version: {len(unsteady)} of {len({r['case'] for r in new_rows})}")

print("\nThe judge, compared with people:")
for name, share in lab.judge_report(judged()).items():
    print(f"  {name:<15}{share:>5.0%}")

decision, reasons = lab.decide(rows)
print(f"\nDecision: {decision.upper()}")
for reason in reasons:
    print(f"  - {reason}")
