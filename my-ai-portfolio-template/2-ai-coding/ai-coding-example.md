# AI-Assisted Coding: Supplier Performance Evaluator

## 1. Project Overview

I developed a Supplier Performance Evaluator using Python, Pandas and Streamlit with assistance from Generative AI tools.

The application analyses supplier delivery performance, rejection rates and average unit prices to calculate weighted supplier scores.

## 2. Code Developed with AI Assistance

AI assisted me in developing and improving the following components:

- CSV dataset loading and validation using Pandas.
- Supplier performance metric calculations.
- Weighted supplier scoring using Python.
- Streamlit application interface.
- Groq API integration for AI-generated supplier reports.
- Automated testing using Pytest.

## 3. Bug Identified

**Problem:** Pending purchase orders were being treated as late orders.

An order that had not yet reached its expected delivery date could negatively affect the supplier's delivery performance.

## 4. How I Identified the Bug

I reviewed the supplier delivery calculation and noticed that all purchase orders without a received date were grouped together.

This did not distinguish between orders that were still within their expected delivery period and orders that had already exceeded their expected delivery date.

I then created test cases using different expected and received dates to check the calculation.

## 5. Fix Implemented

I improved the data-processing logic by introducing separate classifications:

- On-time orders: Received on or before the expected date.
- Late orders: Received after the expected date.
- Pending orders: Not received, but the expected date has not passed.
- Overdue orders: Not received and the expected date has passed.

Future-due pending orders are excluded from the delivery-rate denominator.

## 6. Testing and Verification

I used Pytest to verify the updated calculations.

Automated testing result:

- Total automated tests: 11
- Passed: 11
- Failed: 0

The tests included pending and overdue classification, delivery-rate calculations, quality calculations and supplier scoring.

## 7. What I Learned

AI-assisted coding helped me understand the problem, improve the implementation and create automated tests.

However, I learned that AI-generated code should not be accepted without verification. Testing different inputs helped me identify and correct a calculation issue.
