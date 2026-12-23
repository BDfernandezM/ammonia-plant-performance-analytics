
"""
Ammonia Plant Synthetic Data Generator
Author: Boris Dario Fernandez Montemayor
Version: 0.2.0
"""

import numpy as np
import pandas as pd
from pathlib import Path

rng = np.random.default_rng(42)

# Engineering assumptions
DAYS = 365
DESIGN_CAPACITY = 1500.0
NG_LHV = 0.0358
STEAM_NET_ENTHALPY = 2.5
POWER_FACTOR = 0.0036

dates = pd.date_range(
    start="2026-01-01",
    periods=DAYS,
    freq="D"
)

records = []

for day, date in enumerate(dates):

    if 180 <= day < 194:
        status = "Planned Shutdown"
        hours = 0
        load = 0

    elif rng.random() < 0.025:
        status = "Unplanned Shutdown"
        hours = rng.uniform(0, 12)
        load = rng.uniform(0.60, 0.85)

    elif rng.random() < 0.15:
        status = "Reduced Load"
        hours = 24
        load = rng.uniform(0.65, 0.85)

    else:
        status = "Normal Operation"
        hours = 24
        load = rng.uniform(0.90, 1.00)

    production = DESIGN_CAPACITY * load * hours / 24

    gas_feed = production * rng.uniform(480, 510)
    gas_fuel = production * rng.uniform(240, 280)

    steam = production * rng.uniform(0.05, 0.15)
    power = production * rng.uniform(30, 45)

    standby_fraction = (24 - hours) / 24

    gas_fuel += 5000 * standby_fraction
    power += 12000 * standby_fraction

    total_energy = (
        (gas_feed + gas_fuel) * NG_LHV
        + steam * STEAM_NET_ENTHALPY
        + power * POWER_FACTOR
    )

    records.append({
        "date": date,
        "design_capacity_mt_day": DESIGN_CAPACITY,
        "ammonia_production_mt": production,
        "operating_hours": hours,
        "natural_gas_feed_nm3": gas_feed,
        "natural_gas_fuel_nm3": gas_fuel,
        "steam_import_mt": steam,
        "electricity_import_kwh": power,
        "total_energy_gj": total_energy,
        "plant_status": status
    })

df = pd.DataFrame(records)

project_root = Path(__file__).resolve().parents[1]
output_dir = project_root / "data"
output_dir.mkdir(parents=True, exist_ok=True)

output_file = output_dir / "synthetic_ammonia_2026.csv"

df.to_csv(output_file, index=False, float_format="%.4f")

print("Synthetic dataset generated successfully.")
print(f"Total records: {len(df)}")
print(f"Total variables: {len(df.columns)}")
print(f"Output file: {output_file}")

print("\nOperating status distribution:")
print(df["plant_status"].value_counts())

print("\nFirst five records:")
print(df.head())
