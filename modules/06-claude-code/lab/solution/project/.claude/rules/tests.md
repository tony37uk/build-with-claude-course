---
paths:
  - "tests/**"
---

# Writing tests

- Name each test after the behaviour it checks, such as `test_half_price`.
- Use one assert for each idea.
- Never use real customer data.
- Do not mock the `prices` package. It is fast enough to run for real.
