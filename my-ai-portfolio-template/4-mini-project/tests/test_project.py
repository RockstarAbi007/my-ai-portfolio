
import pandas as pd
import pytest

from src.data_processor import (
    validate_columns,
    validate_data,
    calculate_supplier_metrics
)

from src.scoring_engine import (
    calculate_supplier_scores,
    verify_supplier_scores
)


def make_sample_data():
    return pd.DataFrame([
        {
            "po_id": "PO001",
            "supplier": "Supplier A",
            "order_date": "2026-01-01",
            "expected_date": "2026-01-10",
            "received_date": "2026-01-09",
            "units_ordered": 100,
            "units_rejected": 2,
            "unit_price": 50
        },
        {
            "po_id": "PO002",
            "supplier": "Supplier A",
            "order_date": "2026-01-01",
            "expected_date": "2026-01-10",
            "received_date": "2026-01-12",
            "units_ordered": 100,
            "units_rejected": 3,
            "unit_price": 50
        },
        {
            "po_id": "PO003",
            "supplier": "Supplier A",
            "order_date": "2026-01-01",
            "expected_date": "2026-02-10",
            "received_date": None,
            "units_ordered": 100,
            "units_rejected": 0,
            "unit_price": 50
        },
        {
            "po_id": "PO004",
            "supplier": "Supplier A",
            "order_date": "2026-01-01",
            "expected_date": "2026-01-15",
            "received_date": None,
            "units_ordered": 100,
            "units_rejected": 0,
            "unit_price": 50
        }
    ])


def test_required_columns():
    df = make_sample_data()
    assert validate_columns(df) is True


def test_missing_column():
    df = make_sample_data().drop(columns=["unit_price"])

    with pytest.raises(ValueError):
        validate_columns(df)


def test_valid_data():
    df = make_sample_data()
    assert validate_data(df) is True


def test_duplicate_purchase_order_id():
    df = make_sample_data()
    df.loc[1, "po_id"] = "PO001"

    with pytest.raises(ValueError):
        validate_data(df)


def test_pending_and_overdue_classification():
    df = make_sample_data()
    validate_data(df)

    metrics = calculate_supplier_metrics(
        df,
        as_of_date="2026-01-20"
    )

    supplier = metrics.iloc[0]

    assert supplier["on_time_orders"] == 1
    assert supplier["late_orders"] == 1
    assert supplier["pending_orders"] == 1
    assert supplier["overdue_orders"] == 1


def test_delivery_rate_excludes_future_pending():
    df = make_sample_data()
    validate_data(df)

    metrics = calculate_supplier_metrics(
        df,
        as_of_date="2026-01-20"
    )

    supplier = metrics.iloc[0]

    # 1 on-time order / 3 eligible orders * 100
    assert supplier["on_time_rate"] == pytest.approx(33.33, abs=0.01)


def test_quality_rate():
    df = make_sample_data()
    validate_data(df)

    metrics = calculate_supplier_metrics(
        df,
        as_of_date="2026-01-20"
    )

    supplier = metrics.iloc[0]

    # 5 rejected units / 200 received units * 100
    assert supplier["rejection_rate"] == pytest.approx(2.5)


def test_single_order_supplier():
    df = make_sample_data().iloc[[0]].copy()
    df["supplier"] = "Single Order Supplier"

    validate_data(df)

    metrics = calculate_supplier_metrics(
        df,
        as_of_date="2026-01-20"
    )

    assert len(metrics) == 1
    assert metrics.iloc[0]["on_time_rate"] == 100.0


def test_supplier_scoring():
    result = verify_supplier_scores()
    assert result["passed"] is True


def test_supplier_ranking():
    metrics = pd.DataFrame([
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

    scores = calculate_supplier_scores(metrics)

    assert scores.iloc[0]["supplier"] == "Supplier A"
    assert scores.iloc[0]["rank"] == 1
    assert scores.iloc[1]["rank"] == 2


def test_empty_metrics_rejected():
    with pytest.raises(ValueError):
        calculate_supplier_scores(pd.DataFrame())
