# NEXUS - Sample Input and Output

## 1. Sample Input

The application accepts a CSV file containing purchase order information.

The dataset includes information such as:

- Purchase order ID
- Supplier name
- Order date
- Expected delivery date
- Actual delivery date
- Ordered quantity
- Rejected quantity
- Unit price

**Input file:** `data/purchase_orders.csv`

## 2. Processing Workflow

1. Upload the purchase order CSV file.
2. Validate the dataset.
3. Process supplier delivery and quality information.
4. Calculate supplier performance metrics.
5. Apply the weighted scoring methodology.
6. Rank suppliers based on their calculated scores.
7. Generate AI-assisted supplier reviews and recommendations.

## 3. Expected Output

The application provides:

- Supplier performance metrics.
- Delivery performance analysis.
- Quality and rejection analysis.
- Cost performance evaluation.
- Weighted supplier scores.
- Supplier rankings.
- AI-generated supplier reviews.
- Supplier improvement recommendations.

## 4. Verification

The application output should be checked against the uploaded dataset and Python scoring calculations.

Supplier scores should be calculated by the scoring engine. Generative AI is used for explanations and recommendations, not for determining supplier rankings.

## 5. Evidence

Screenshots of actual application results should be added here after capturing them from the running Streamlit application.
