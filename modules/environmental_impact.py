
from modules.route_optimizer import calculate_distance


def calculate_environmental_impact(
    df,
    optimized_distance,
    depot_lat=12.9716,
    depot_lon=77.5946
):
    """
    Estimate environmental impact using illustrative
    diesel vehicle assumptions.
    """

    # Assumptions for demonstration
    mileage = 8.0          # km per litre
    co2_factor = 2.68      # kg CO2 per litre of diesel

    # Select bins requiring collection
    collection_bins = df[df["Fill_Level"] >= 80]

    # Baseline: separate depot round trips for each bin
    baseline_distance = 0

    for _, row in collection_bins.iterrows():

        distance = calculate_distance(
            depot_lat,
            depot_lon,
            row["Latitude"],
            row["Longitude"]
        )

        baseline_distance += 2 * distance

    # Distance saved through optimized routing
    distance_saved = max(
        0,
        baseline_distance - optimized_distance
    )

    # Fuel calculations
    baseline_fuel = baseline_distance / mileage
    optimized_fuel = optimized_distance / mileage

    fuel_saved = distance_saved / mileage

    # Estimated emissions
    baseline_emissions = baseline_fuel * co2_factor
    optimized_emissions = optimized_fuel * co2_factor

    co2_avoided = fuel_saved * co2_factor

    return {
        "baseline_distance": round(baseline_distance, 2),
        "optimized_distance": round(optimized_distance, 2),
        "distance_saved": round(distance_saved, 2),
        "baseline_fuel": round(baseline_fuel, 2),
        "optimized_fuel": round(optimized_fuel, 2),
        "fuel_saved": round(fuel_saved, 2),
        "baseline_emissions": round(baseline_emissions, 2),
        "optimized_emissions": round(optimized_emissions, 2),
        "co2_avoided": round(co2_avoided, 2)
    }
