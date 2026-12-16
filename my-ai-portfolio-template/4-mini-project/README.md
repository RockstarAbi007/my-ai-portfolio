# NEXUS - Supplier Performance Evaluator

## 1. Project Overview

NEXUS is an AI-assisted Supplier Performance Evaluation System developed to analyze supplier performance using purchase order data.

The application evaluates suppliers based on delivery performance, product quality and pricing. It calculates performance scores, ranks suppliers and uses Generative AI to create supplier reviews and improvement recommendations.

## 2. Problem Statement

Organizations often face difficulties evaluating supplier performance because purchase order information is spread across multiple records.

Manual evaluation can be time-consuming and may lead to inconsistent comparisons.

NEXUS addresses this problem through automated data processing, weighted supplier scoring and AI-generated reports.

## 3. Objectives

- Automate supplier performance evaluation.
- Calculate delivery, quality and cost metrics.
- Rank suppliers using a weighted scoring system.
- Generate AI-based supplier performance reviews.
- Produce professional supplier improvement emails and summaries.

## 4. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming |
| Pandas | Data processing |
| Streamlit | Web application interface |
| Plotly | Data visualization |
| Groq API | Generative AI integration |
| Pytest | Automated testing |

AI Model: `openai/gpt-oss-20b`

## 5. Supplier Scoring Methodology

The application evaluates suppliers using three weighted parameters:

| Parameter | Weight |
|---|---:|
| Delivery Performance | 40% |
| Product Quality | 35% |
| Cost Performance | 25% |
| **Total** | **100%** |

The final supplier score is calculated using Python-based scoring logic.

Supplier rankings are determined by the calculated scores, not by the AI model.

## 6. Key Features

- CSV dataset upload and validation.
- Supplier performance analysis.
- Delivery performance calculation.
- Quality and rejection analysis.
- Supplier scoring and ranking.
- Interactive performance visualizations.
- AI-generated supplier reviews.
- Supplier improvement email generation.
- Overall supplier performance summaries.

## 7. Project Structure

```text
4-mini-project/
├── app.py
├── requirements.txt
├── generate_dataset.py
├── .env.example
├── .gitignore
├── test-log.md
├── data/
│   └── purchase_orders.csv
├── prompts/
│   ├── supplier_review.txt
│   ├── improvement_email.txt
│   └── overall_summary.txt
├── src/
│   ├── data_processor.py
│   ├── scoring_engine.py
│   └── ai_engine.py
└── tests/
    └── test_project.py
```

## 8. Installation and Execution

### Step 1: Clone the repository

```bash
git clone https://github.com/RockstarAbi007/my-ai-portfolio.git
```

Navigate into the project folder.

### Step 2: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 3: Configure the API key

Create a `.env` file using `.env.example` as a reference.

Add your Groq API key:

```env
GROQ_API_KEY=your_groq_api_key_here
```

Never upload your actual `.env` file to GitHub.

### Step 4: Run the application

```bash
streamlit run app.py
```

## 9. Testing Results

The project was tested using manual and automated testing.

| Testing Category | Total | Passed | Failed |
|---|---:|---:|---:|
| Manual Testing | 10 | 10 | 0 |
| Automated Testing | 11 | 11 | 0 |
| **Total** | **21** | **21** | **0** |

Automated testing command:

```bash
python -m pytest tests/test_project.py -v
```

Refer to `test-log.md` for the detailed testing record.

## 10. Responsible AI

- Supplier scores are calculated using deterministic Python logic.
- AI-generated recommendations use the supplied performance metrics.
- AI-generated content should be reviewed by a human before business decisions.
- API credentials are stored in environment variables.
- The sample purchase order dataset is synthetic.

## 11. Future Improvements

- Deploy the application online.
- Add supplier performance forecasting.
- Integrate database connectivity.
- Add downloadable supplier comparison reports.
- Introduce advanced predictive analytics.

## 12. Project Status

**Development and testing completed.**

The application is designed to demonstrate the integration of Python-based data analytics and Generative AI in supplier performance management.
