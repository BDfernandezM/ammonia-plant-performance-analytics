
"""
Ammonia Plant Performance Calculator
Author: Boris Dario Fernandez Montemayor
Version: 0.1.0

Preliminary engineering calculations using synthetic data.
"""

# Reference plant parameters
design_capacity = 1500.0       # MT/day
actual_production = 1425.0     # MT/day
total_energy = 41325.0         # GJ/day

# Energy conversion factor
GJ_PER_GCAL = 4.184

# Performance calculations
capacity_utilization = (
    actual_production / design_capacity
) * 100

specific_energy_gj = (
    total_energy / actual_production
)

specific_energy_gcal = (
    specific_energy_gj / GJ_PER_GCAL
)

production_shortfall = max(
    0, design_capacity - actual_production
)

# Display results
print("=" * 50)
print("AMMONIA PLANT PERFORMANCE CALCULATOR")
print("=" * 50)

print(f"Design capacity: {design_capacity:.2f} MT/day")
print(f"Actual production: {actual_production:.2f} MT/day")
print(f"Capacity utilization: {capacity_utilization:.2f}%")
print(f"Specific energy: {specific_energy_gj:.2f} GJ/MT")
print(f"Specific energy: {specific_energy_gcal:.3f} Gcal/MT")
print(f"Production shortfall: {production_shortfall:.2f} MT/day")

print("=" * 50)
print("Note: All input data are synthetic.")
