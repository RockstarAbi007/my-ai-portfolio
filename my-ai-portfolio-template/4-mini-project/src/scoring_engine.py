
import pandas as pd


DELIVERY_WEIGHT = 0.40
QUALITY_WEIGHT = 0.35
COST_WEIGHT = 0.25


def calculate_supplier_scores(metrics_df):
    """
    Calculate supplier scores using the required weighted model:

    Delivery: 40%
    Quality: 35%
    Cost: 25%

    Supplier ranking is calculated entirely using Python.
    """

    if metrics_df is None or metrics_df.empty:
        raise ValueError(
            "No supplier metrics available for scoring."
        )

    required_metrics = [
        "supplier",
        "on_time_rate",
        "rejection_rate",
        "average_price"
    ]

    missing = [
        column for column in required_metrics
        if column not in metrics_df.columns
    ]

    if missing:
        raise ValueError(
            f"Missing scoring metrics: {', '.join(missing)}"
        )

    scores = metrics_df.copy()

    numeric_columns = [
        "on_time_rate",
        "rejection_rate",
        "average_price"
    ]

    for column in numeric_columns:
        scores[column] = pd.to_numeric(
            scores[column],
            errors="coerce"
        )

        if scores[column].isna().any():
            raise ValueError(
                f"Invalid or missing values in {column}."
            )

    if (scores["on_time_rate"] < 0).any() or (
        scores["on_time_rate"] > 100
    ).any():
        raise ValueError(
            "On-time rates must be between 0 and 100."
        )

    if (scores["rejection_rate"] < 0).any():
        raise ValueError(
            "Rejection rates cannot be negative."
        )

    if (scores["average_price"] <= 0).any():
        raise ValueError(
            "Average supplier prices must be greater than zero."
        )

    # Confirm that the scoring weights total 100%.
    total_weight = (
        DELIVERY_WEIGHT
        + QUALITY_WEIGHT
        + COST_WEIGHT
    )

    if not abs(total_weight - 1.0) < 1e-9:
        raise ValueError(
            "Scoring weights must add up to 100%."
        )

    # 1. Delivery score
    scores["delivery_score"] = (
        scores["on_time_rate"].clip(0, 100)
    )

    # 2. Quality score
    scores["quality_score"] = (
        100 - scores["rejection_rate"]
    ).clip(0, 100)

    # 3. Cost score
    lowest_price = scores["average_price"].min()

    scores["cost_score"] = (
        lowest_price / scores["average_price"]
    ) * 100

    scores["cost_score"] = scores["cost_score"].clip(0, 100)

    # 4. Weighted overall score
    scores["overall_score"] = (
        scores["delivery_score"] * DELIVERY_WEIGHT
        + scores["quality_score"] * QUALITY_WEIGHT
        + scores["cost_score"] * COST_WEIGHT
    )

    scores["overall_score"] = (
        scores["overall_score"].clip(0, 100)
    )

    # 5. Rank suppliers
    scores = scores.sort_values(
        by=["overall_score", "supplier"],
        ascending=[False, True]
    ).reset_index(drop=True)

    scores["rank"] = range(1, len(scores) + 1)

    return scores


def verify_supplier_scores():
    """
    Deterministic manual calculation check for two suppliers.

    Supplier A:
        Delivery = 90
        Rejection = 2%
        Price = 50

    Supplier B:
        Delivery = 80
        Rejection = 5%
        Price = 40

    Lowest price = 40.
    """

    sample_metrics = pd.DataFrame([
        {
            "supplier": "Supplier A",
            "on_time_rate": 90,
            "rejection_rate": 2,
            "average_price": 50
        },
        {
            "supplier": "Supplier B",
            "on_time_rate": 80,
            "rejection_rate": 5,
            "average_price": 40
        }
    ])

    result = calculate_supplier_scores(sample_metrics)

    expected_a = (
        90 * 0.40
        + 98 * 0.35
        + 80 * 0.25
    )

    expected_b = (
        80 * 0.40
        + 95 * 0.35
        + 100 * 0.25
    )

    actual_a = result.loc[
        result["supplier"] == "Supplier A",
        "overall_score"
    ].iloc[0]

    actual_b = result.loc[
        result["supplier"] == "Supplier B",
        "overall_score"
    ].iloc[0]

    assert abs(actual_a - expected_a) < 0.000001
    assert abs(actual_b - expected_b) < 0.000001

    return {
        "Supplier A expected": round(expected_a, 2),
        "Supplier A actual": round(actual_a, 2),
        "Supplier B expected": round(expected_b, 2),
        "Supplier B actual": round(actual_b, 2),
        "passed": True
    }
