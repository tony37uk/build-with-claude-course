# Prices

Works out sale prices for the online shop.

## Commands

- Run the tests: `python -m pytest tests/check_*.py`
- There is no build step.

## Conventions

- Keep all money in whole pence, as integers. Floats caused rounding errors in the past.
- Raise `ValueError` for bad input, and say what the allowed range is.
- Work on a branch. Someone in the team merges to `main`.

## Layout

- `prices/`: the package
- `tests/`: files are named `check_*.py`, not `test_*.py`
