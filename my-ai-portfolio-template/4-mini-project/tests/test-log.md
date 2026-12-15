# NEXUS Supplier Performance Evaluator - Test Log

## 1. Automated Testing

**Testing Framework:** Pytest

**Command:**
```bash
python -m pytest tests/test_project.py -v
```

### Recorded Results

| Metric | Result |
|---|---:|
| Total tests | 11 |
| Passed | 11 |
| Failed | 0 |

**Status:** All 11 automated tests passed.

## 2. Manual Testing

The following cases must be tested using the Streamlit application.

| Test Case | Expected Result | Actual Result |
|---|---|---|
| Valid CSV upload | Dataset loads successfully | Pending |
| Empty CSV | Clear error message | Pending |
| Missing columns | Validation error | Pending |
| Duplicate purchase order IDs | Validation error | Pending |
| Single-order supplier | Metrics calculated correctly | Pending |
| Pending order | Not incorrectly counted as late | Pending |
| Overdue order | Correctly identified | Pending |
| Supplier score calculation | Matches manual calculation | Pending |
| AI supplier review | Professional review generated | Pending |
| AI improvement email | Relevant email generated | Pending |

## 3. Improvement Evidence

An improvement was made to delivery-date handling.

The application distinguishes between:
- On-time orders
- Late orders
- Pending orders
- Overdue orders

Future-due pending orders are excluded from the delivery-rate denominator.

**Re-test evidence:** Automated test suite passed 11/11 tests. Record the corresponding manual test results after testing the application.

## 4. Observations

Manual testing and AI API testing are still to be completed and documented.

## 5. Conclusion

The automated test suite passed all 11 tests. Additional manual testing is required to verify the complete application workflow.
