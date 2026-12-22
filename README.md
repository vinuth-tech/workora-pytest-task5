# Unit tests for the demo shop's pricing code

pytest tests for pricing.py, the price rules of a made-up demo shop. Written for the Workora Software Testing internship, Task 5. The rules come from requirements.md in the testing practice pack: CA-2 and PR-1 to PR-8.

## What is in this repository

| File | What it is |
|:--------------------------|:-------------------------------------------------------|
| pricing.py | The code under test, unchanged |
| test_pricing_example.py | The two example tests from the practice pack |
| test_pricing.py | My tests, with at least one for every price rule |
| pricing_fixed.py | A copy of pricing.py with one bug fixed |
| test_fixed.py | The tests for that fix |
| coverage.md | The coverage report for pricing.py |
| requirements.txt | The packages the tests need |

## How to run the tests

1. Make and turn on a virtual environment: `python -m venv .venv`, then `.venv\Scripts\activate` (Windows)
2. Install the packages: `python -m pip install -r requirements.txt`
3. Run the tests: `python -m pytest -v`
4. Measure coverage: `python -m pytest --cov=pricing --cov-report=term-missing --cov-report=markdown:coverage.md`

## Test results

- Tests passed, out of how many: 26 out of 36 (including the 2 example tests)
- Tests failed: 10 (caused by 6 bugs)

## Bugs found

| Bug | Rule | Test that fails | Input | Expected | Actual |
|:-------|:------|:--------------------|:--------------------|:----------|:----------|
| BUG-1 | CA-2 | test_quantity_outside_rule_is_refused[0] | line_total(125, 0) | ValueError | Accepted |
| BUG-2 | PR-3 | test_save50_boundary[500.0-True-50.0], test_order_total[cart2...] | SAVE50, subtotal 500, member | 50.00 off, total 449.00 | 0.00 off, total 499.00 |
| BUG-3 | PR-4 | test_welcome10[True-0.0], test_order_total[cart4...] | WELCOME10, subtotal 899, member | 0.00 off, total 858.10 | 89.90 off, total 768.20 |
| BUG-4 | PR-5 | test_code_in_small_letters[save50], [Save50] | save50 / Save50 | 50.00 off | ValueError: unknown coupon code |
| BUG-5 | PR-6 | test_delivery_boundary[999.0-0.0] | delivery_fee(999.00) | 0.00 | 49.00 |
| BUG-6 | PR-7 | test_discount_is_rounded[99.99-10.0], [100.05-10.01] | 10% of 99.99 / 100.05 | 10.00 / 10.01 | 9.99 / 10.00 |

Add a row for every bug. When one bug makes several tests fail, list it once and name each test.

## Coverage

- Coverage of pricing.py, in percent: 100%
- Lines still missing, if any, and why: none

The full report is in coverage.md.

## The bug I fixed

- The bug, from the list above: BUG-5
- The line in pricing_fixed.py before the fix: `return 0.0 if amount_after_discounts > FREE_DELIVERY_FROM else DELIVERY_FEE`
- The same line after the fix: `return 0.0 if amount_after_discounts >= FREE_DELIVERY_FROM else DELIVERY_FEE`
- The test that now passes, with the output of `python -m pytest test_fixed.py -v`:

```
test_fixed.py::test_fixed_copy_still_adds_up_a_cart PASSED               [ 50%]
test_fixed.py::test_delivery_is_free_at_exactly_999 PASSED               [100%]
============================== 2 passed in 0.01s ===============================
```

## Why tests are best written with the code

It is best to write tests together with the code, because at that time the rule is fresh in our mind. If a test fails immediately, we know that the mistake is in the few lines we just wrote, so it is quick to find and fix. If testing is left for later, the bug may already be used by other parts of the program, and fixing it takes more time. In this task, a small mistake of using "greater than" in place of "greater than or equal to" made a customer pay 49 rupees extra. A boundary test written along with that line would have caught it at once. Tests also protect the code in future. When someone changes a price rule, the old tests run again in a few seconds and show if something that was working has broken. They also explain the rules to a new developer. So tests are not extra work at the end; they are a part of writing good code.
