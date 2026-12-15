# NEXUS: Supplier Performance Evaluator

## 1. Project Overview

NEXUS is an AI-assisted supplier performance evaluation application developed using Python, Pandas, Streamlit, Plotly and the Groq API.

It helps analyse supplier performance using purchase order data and generates AI-assisted reports.

## 2. Problem Statement

Manually evaluating supplier delivery, product quality and pricing can be time-consuming. NEXUS aims to simplify this process through automated data analysis and AI-assisted reporting.

## 3. Project Objectives

- Analyse supplier performance using purchase order data.
- Calculate delivery and quality metrics.
- Evaluate supplier costs.
- Generate weighted supplier performance scores.
- Rank suppliers based on calculated scores.
- Generate AI-assisted supplier reviews and reports.

## 4. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application development |
| Pandas | Data processing and calculations |
| Streamlit | Web application interface |
| Plotly | Data visualisation |
| Groq API | AI-generated reports |
| Pytest | Automated testing |

## 5. Scoring Method

The application uses the following weighted scoring system:

- Delivery: 40%
- Quality: 35%
- Cost: 25%

Supplier rankings are determined by the coded scoring engine, not by AI judgement.

## 6. Main Features

1. CSV dataset upload and validation.
2. Supplier performance analysis.
3. Interactive charts and scorecards.
4. AI-generated quarterly supplier reviews.
5. Supplier improvement email generation.
6. Overall supplier performance summaries.

## 7. Testing

The automated test suite contains 11 tests.

**Recorded result:**
- Passed: 11
- Failed: 0

Manual application testing and AI API testing must be documented separately after completion.

## 8. Responsible AI

- Supplier scores are calculated using Python.
- AI is used for written reports, not supplier ranking.
- Generated information should be checked against actual data.
- API keys and confidential information must not be uploaded to GitHub.
- Synthetic purchase order data is used for demonstration.

## 9. Future Improvements

- Database integration.
- Live supplier data integration.
- More advanced analytics.
- Additional reporting features.

## 10. Conclusion

NEXUS demonstrates how Python-based data analysis and Generative AI can work together to support supplier performance evaluation and procurement reporting.
