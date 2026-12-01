
import pandas as pd
import math


def calculate_distance(lat1, lon1, lat2, lon2):
    """
    Calculate geographical distance between two locations
    using the Haversine formula.
    """

    earth_radius = 6371  # kilometres

    lat1 = math.radians(lat1)
    lon1 = math.radians(lon1)
    lat2 = math.radians(lat2)
    lon2 = math.radians(lon2)

    dlat = lat2 - lat1
    dlon = lon2 - lon1

    a = (
        math.sin(dlat / 2) ** 2
        + math.cos(lat1)
        * math.cos(lat2)
        * math.sin(dlon / 2) ** 2
    )

    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))

    return earth_radius * c


def optimize_route(df, depot_lat=12.9716, depot_lon=77.5946):
    """
    Generate an efficient collection sequence
    for dustbins with fill level >= 80%.
    """

    # Select bins requiring collection
    collection_bins = df[df["Fill_Level"] >= 80].copy()

    if collection_bins.empty:
        return collection_bins, 0.0

    remaining = collection_bins.to_dict("records")

    current_lat = depot_lat
    current_lon = depot_lon

    optimized_route = []
    total_distance = 0.0

    # Nearest Neighbour Algorithm
    while remaining:

        nearest_bin = min(
            remaining,
            key=lambda bin_data: calculate_distance(
                current_lat,
                current_lon,
                bin_data["Latitude"],
                bin_data["Longitude"]
            )
        )

        distance = calculate_distance(
            current_lat,
            current_lon,
            nearest_bin["Latitude"],
            nearest_bin["Longitude"]
        )

        total_distance += distance

        nearest_bin["Distance_From_Previous_KM"] = round(
            distance, 2
        )

        optimized_route.append(nearest_bin)

        current_lat = nearest_bin["Latitude"]
        current_lon = nearest_bin["Longitude"]

        remaining.remove(nearest_bin)

    # Return to depot
    return_distance = calculate_distance(
        current_lat,
        current_lon,
        depot_lat,
        depot_lon
    )

    total_distance += return_distance

    route_df = pd.DataFrame(optimized_route)

    route_df["Collection_Order"] = range(
        1, len(route_df) + 1
    )

    return route_df, round(total_distance, 2)
