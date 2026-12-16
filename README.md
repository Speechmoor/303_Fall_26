# 303_Fall_26

IST 303 (Software Development), Fall 2026: individual exercises.

## Pair Exercise #3: Functions and Classes

Completed individually by **Bobby Cruz** (no partner).

- `pe3.py`: Caesar cipher `encode`/`decode`, and the `BankAccount`, `SavingsAccount` and `CheckingAccount` classes
- `test_pe3.py`, `pytest.ini`: the provided tests

Run the tests from this folder:

```
pytest -v test_pe3.py
```

Result: 25 passed, 2 xfailed (the 2 XFAIL tests are expected).

## Pair Exercise #4: Concurrency

Completed individually by **Bobby Cruz** (no partner).

- `pe4.py`: downloads the references for Wikipedia topics related to "generative artificial intelligence" and saves each to `<title>.txt`, first sequentially (Section A) and then concurrently with `ThreadPoolExecutor` (Section B), printing the time each took.

Run it (requires `pip install wikipedia`):

```
python pe4.py
```
