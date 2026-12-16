
import pandas as pd
import random
from datetime import datetime, timedelta
from pathlib import Path

# Make generated data reproducible
random.seed(42)

# Six suppliers with different performance characteristics
suppliers = {
    "Supplier A": {"delay": 0.05, "rejection": 0.01, "price": 50},
    "Supplier B": {"delay": 0.10, "rejection": 0.02, "price": 60},
    "Supplier C": {"delay": 0.25, "rejection": 0.04, "price": 45},
    "Supplier D": {"delay": 0.40, "rejection": 0.06, "price": 55},
    "Supplier E": {"delay": 0.55, "rejection": 0.12, "price": 48},
    "Supplier F": {"delay": 0.20, "rejection": 0.03, "price": 40},
}

records = []

start_date = datetime(2026, 1, 1)

# Generate 180 purchase orders
for i in range(1, 181):

    supplier = random.choice(list(suppliers.keys()))
    profile = suppliers[supplier]

    order_date = start_date + timedelta(days=random.randint(0, 270))
    expected_date = order_date + timedelta(days=random.randint(5, 15))

    units_ordered = random.randint(50, 500)

    # Generate actual delivery date or pending order
    if random.random() < 0.05:
        received_date = None
        units_rejected = 0
    else:
        delay = 0

        if random.random() < profile["delay"]:
            delay = random.randint(1, 8)
        else:
            delay = random.randint(-3, 0)

        received_date = expected_date + timedelta(days=delay)

        units_rejected = int(
            units_ordered * random.uniform(
                profile["rejection"] * 0.5,
                profile["rejection"] * 1.5
            )
        )

    unit_price = round(
        profile["price"] * random.uniform(0.90, 1.10), 2
    )

    records.append({
        "po_id": f"PO{i:04d}",
        "supplier": supplier,
        "order_date": order_date.strftime("%Y-%m-%d"),
        "expected_date": expected_date.strftime("%Y-%m-%d"),
        "received_date": (
            received_date.strftime("%Y-%m-%d")
            if received_date else None
        ),
        "units_ordered": units_ordered,
        "units_rejected": units_rejected,
        "unit_price": unit_price
    })

# Create DataFrame
df = pd.DataFrame(records)

# Save CSV inside data folder
output_path = Path(__file__).parent / "data" / "purchase_orders.csv"
output_path.parent.mkdir(parents=True, exist_ok=True)

df.to_csv(output_path, index=False)

print("Dataset generated successfully!")
print(f"Total purchase orders: {len(df)}")
print(f"Total suppliers: {df['supplier'].nunique()}")
print(f"Saved to: {output_path}")
