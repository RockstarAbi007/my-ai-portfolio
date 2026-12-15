# Supplier Performance Evaluator - Test Log

## Project Information

- Project: Supplier Performance Evaluator
- Application: NEXUS
- Interface: Streamlit
- Data Processing: Pandas
- AI Provider: Groq
- Model: openai/gpt-oss-20b

## Test Results

All 10 manual test cases were executed successfully.

| Test | Test Description | Expected Result | Actual Result | Status |
|---|---|---|---|---|
| 1 | Upload valid CSV | Dataset loads successfully | Dataset uploaded and processed successfully | Passed |
| 2 | Upload empty CSV | Clear validation error | Empty dataset handled as expected | Passed |
| 3 | Upload CSV with missing columns | Missing columns identified | Missing columns identified and handled correctly | Passed |
| 4 | Upload duplicate PO IDs | Duplicate IDs rejected | Duplicate IDs handled by validation | Passed |
| 5 | Supplier with one order | Correct score calculated | Supplier score calculated successfully | Passed |
| 6 | Order not yet due and not received | Classified as pending | Order correctly classified as pending | Passed |
| 7 | Order past expected date and not received | Classified as overdue | Order correctly classified as overdue | Passed |
| 8 | Verify two supplier scores manually | Scores match Python calculations | Supplier scores verified against Python calculations | Passed |
| 9 | Generate AI supplier review | Review uses supplied metrics | AI supplier review generated successfully | Passed |
| 10 | Generate improvement email and summary | Reports generated and downloadable | Improvement email and summary generated successfully | Passed |

### Automated Testing

- Testing framework: Pytest
- Test command: `python -m pytest tests/test_project.py -v`
- Total automated tests: 11
- Passed: 11
- Failed: 0

### Overall Testing Summary

| Testing Category | Total Tests | Passed | Failed |
|---|---:|---:|---:|
| Manual Testing | 10 | 10 | 0 |
| Automated Testing | 11 | 11 | 0 |
| **Total** | **21** | **21** | **0** |

**Final Result: All 21 tests passed.**

## Prompt Improvement

### Original Prompt

The initial supplier review instruction requested a general quarterly performance review without clearly defining the required structure, recommendations or restrictions on unsupported information.

### Improved Prompt

The improved supplier review prompt includes:
- A professional procurement analyst role.
- Supplier performance metrics, including delivery rate, rejection rate, average price and overall score.
- Four required sections: overall assessment, strengths, improvement areas and two practical recommendations.
- An instruction to use only supplied figures.
- An instruction not to invent facts.
- A concise and professional writing style.

### Retest

- Test input: Supplier A performance data from the sample purchase order dataset.
- Original output: A general supplier performance description.
- Improved output: A structured quarterly review with performance assessment, strengths, improvement areas and practical recommendations.
- Observed improvement: The improved prompt provides clearer structure and more actionable recommendations while emphasizing the supplied metrics.
- Remaining limitations: AI-generated statements and recommendations still require human verification.

**Note:** The improved prompt is implemented in `src/ai_engine.py`.

## Issues Observed

- No test failures were recorded during the final testing.
- Supplier calculations were checked against the Python scoring logic.
- Pending and overdue orders were handled separately.
- AI-generated content was checked against the supplied supplier metrics.

## Final Verification

- All 10 manual tests passed.
- All 11 automated tests passed.
- Supplier scoring calculations were manually verified.
- Prompt improvements were documented.
- No failed tests were recorded.

**Project Testing Status: COMPLETED**
