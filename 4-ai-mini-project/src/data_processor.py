
import pandas as pd


REQUIRED_COLUMNS = [
    "po_id",
    "supplier",
    "order_date",
    "expected_date",
    "received_date",
    "units_ordered",
    "units_rejected",
    "unit_price"
]


def load_purchase_orders(file):
    """Read a CSV file and return a DataFrame."""

    try:
        df = pd.read_csv(file)

    except pd.errors.EmptyDataError:
        raise ValueError("The uploaded CSV file is empty.")

    except Exception as error:
        raise ValueError(f"Unable to read CSV file: {error}")

    if df.empty:
        raise ValueError("The CSV file contains no purchase orders.")

    return df


def validate_columns(df):
    """Check that all required columns are present."""

    missing_columns = [
        column for column in REQUIRED_COLUMNS
        if column not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {', '.join(missing_columns)}"
        )

    return True


def validate_data(df):
    """Validate purchase-order values and date relationships."""

    if df.empty:
        raise ValueError("The dataset contains no purchase orders.")

    if df["po_id"].astype(str).str.strip().eq("").any():
        raise ValueError("Purchase order IDs cannot be empty.")

    if df["po_id"].duplicated().any():
        raise ValueError("Duplicate purchase order IDs found.")

    if df["supplier"].isna().any():
        raise ValueError("Supplier names cannot be empty.")

    if df["supplier"].astype(str).str.strip().eq("").any():
        raise ValueError("Supplier names cannot be empty.")

    required_values = [
        "po_id",
        "supplier",
        "order_date",
        "expected_date",
        "units_ordered",
        "units_rejected",
        "unit_price"
    ]

    if df[required_values].isnull().any().any():
        raise ValueError("Missing values found in required columns.")

    numeric_columns = [
        "units_ordered",
        "units_rejected",
        "unit_price"
    ]

    for column in numeric_columns:
        df[column] = pd.to_numeric(
            df[column],
            errors="coerce"
        )

        if df[column].isnull().any():
            raise ValueError(
                f"Invalid numerical values found in {column}."
            )

    if (df["units_ordered"] <= 0).any():
        raise ValueError("Ordered quantities must be positive.")

    if (df["units_rejected"] < 0).any():
        raise ValueError("Rejected quantities cannot be negative.")

    if (df["units_rejected"] > df["units_ordered"]).any():
        raise ValueError(
            "Rejected units cannot exceed ordered units."
        )

    if (df["unit_price"] <= 0).any():
        raise ValueError("Unit prices must be positive.")

    for column in [
        "order_date",
        "expected_date",
        "received_date"
    ]:
        df[column] = pd.to_datetime(
            df[column],
            errors="coerce"
        )

    if df[["order_date", "expected_date"]].isnull().any().any():
        raise ValueError(
            "Invalid order or expected delivery dates."
        )

    if (df["expected_date"] < df["order_date"]).any():
        raise ValueError(
            "Expected date cannot precede order date."
        )

    received_mask = df["received_date"].notna()

    if (
        received_mask
        & (df["received_date"] < df["order_date"])
    ).any():
        raise ValueError(
            "Received date cannot precede order date."
        )

    return True


def calculate_supplier_metrics(df, as_of_date=None):
    """
    Calculate supplier delivery, quality and cost metrics.

    Pending orders:
        Not received and expected date is today or later.

    Overdue orders:
        Not received and expected date is before today.

    Delivery rate:
        On-time received orders / (received orders + overdue orders).

    Future pending orders are excluded from the delivery-rate
    denominator because their delivery deadline has not passed.
    """

    if df.empty:
        raise ValueError("No purchase-order data available.")

    data = df.copy()

    if as_of_date is None:
        today = pd.Timestamp.now().normalize()
    else:
        today = pd.Timestamp(as_of_date).normalize()

    data["order_date"] = pd.to_datetime(
        data["order_date"],
        errors="coerce"
    )

    data["expected_date"] = pd.to_datetime(
        data["expected_date"],
        errors="coerce"
    )

    data["received_date"] = pd.to_datetime(
        data["received_date"],
        errors="coerce"
    )

    results = []

    for supplier, group in data.groupby("supplier"):

        received_mask = group["received_date"].notna()

        received_orders = group[received_mask]

        on_time_orders = received_orders[
            received_orders["received_date"]
            <= received_orders["expected_date"]
        ]

        late_orders = received_orders[
            received_orders["received_date"]
            > received_orders["expected_date"]
        ]

        not_received = group[~received_mask]

        overdue_orders = not_received[
            not_received["expected_date"] < today
        ]

        pending_orders = not_received[
            not_received["expected_date"] >= today
        ]

        total_orders = len(group)

        eligible_delivery_orders = (
            len(received_orders) + len(overdue_orders)
        )

        on_time_rate = (
            len(on_time_orders) / eligible_delivery_orders * 100
            if eligible_delivery_orders > 0
            else 0.0
        )

        # Quality is measured only on orders that have been received.
        received_units = received_orders["units_ordered"].sum()

        rejected_units = received_orders["units_rejected"].sum()

        rejection_rate = (
            rejected_units / received_units * 100
            if received_units > 0
            else 0.0
        )

        # Average price is based on all purchase orders.
        average_price = group["unit_price"].mean()

        results.append({
            "supplier": supplier,
            "total_orders": total_orders,
            "on_time_orders": len(on_time_orders),
            "late_orders": len(late_orders),
            "overdue_orders": len(overdue_orders),
            "pending_orders": len(pending_orders),
            "eligible_delivery_orders": eligible_delivery_orders,
            "on_time_rate": round(on_time_rate, 2),
            "rejected_units": int(rejected_units),
            "rejection_rate": round(rejection_rate, 2),
            "average_price": round(average_price, 2)
        })

    return pd.DataFrame(results)
