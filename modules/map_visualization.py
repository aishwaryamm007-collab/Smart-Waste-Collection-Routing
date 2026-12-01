
import folium


def create_waste_map(
    df,
    route_df=None,
    depot_lat=12.9716,
    depot_lon=77.5946
):

    # Create Bengaluru-focused map
    waste_map = folium.Map(
        location=[12.9352, 77.5850],
        zoom_start=12,
        tiles="OpenStreetMap",
        control_scale=True
    )

    # Add all dustbin locations
    for _, row in df.iterrows():

        fill = row["Fill_Level"]

        if fill >= 80:
            color = "red"
            status = "Collection Required"

        elif fill >= 50:
            color = "orange"
            status = "Nearly Full"

        else:
            color = "green"
            status = "Normal"

        popup = f"""
        <b>Dustbin:</b> {row['Bin_ID']}<br>
        <b>Location:</b> {row['Location']}<br>
        <b>Fill Level:</b> {fill}%<br>
        <b>Status:</b> {status}
        """

        folium.CircleMarker(
            location=[
                row["Latitude"],
                row["Longitude"]
            ],
            radius=9,
            color=color,
            fill=True,
            fill_color=color,
            fill_opacity=0.9,
            weight=2,
            popup=folium.Popup(popup, max_width=250),
            tooltip=f"{row['Bin_ID']} - {fill}%"
        ).add_to(waste_map)

    # Add collection depot
    folium.Marker(
        location=[depot_lat, depot_lon],
        popup="Waste Collection Depot",
        tooltip="Starting and Ending Point",
        icon=folium.Icon(
            color="blue",
            icon="home",
            prefix="fa"
        )
    ).add_to(waste_map)

    # Draw optimized collection route
    if route_df is not None and not route_df.empty:

        route_points = [
            [depot_lat, depot_lon]
        ]

        for _, row in route_df.iterrows():

            lat = row["Latitude"]
            lon = row["Longitude"]

            route_points.append([lat, lon])

        # Return to depot
        route_points.append([
            depot_lat,
            depot_lon
        ])

        # Draw blue route line
        folium.PolyLine(
            locations=route_points,
            color="blue",
            weight=5,
            opacity=0.85,
            tooltip="Optimized Collection Route"
        ).add_to(waste_map)

        # Add numbered collection markers
        for _, row in route_df.iterrows():

            order = int(row["Collection_Order"])

            folium.Marker(
                location=[
                    row["Latitude"],
                    row["Longitude"]
                ],
                tooltip=f"Collection Stop {order}",
                popup=(
                    f"<b>Stop {order}</b><br>"
                    f"Dustbin: {row['Bin_ID']}<br>"
                    f"Location: {row['Location']}<br>"
                    f"Fill Level: {row['Fill_Level']}%"
                ),
                icon=folium.DivIcon(
                    html=f"""
                    <div style="
                        background-color:#1565C0;
                        color:white;
                        border-radius:50%;
                        width:25px;
                        height:25px;
                        text-align:center;
                        line-height:25px;
                        font-weight:bold;
                        border:2px solid white;
                        box-shadow:0 1px 4px #555;
                    ">
                        {order}
                    </div>
                    """
                )
            ).add_to(waste_map)

    # Focus the map on all dustbin locations
    all_points = [
        [depot_lat, depot_lon]
    ]

    for _, row in df.iterrows():

        all_points.append([
            row["Latitude"],
            row["Longitude"]
        ])

    waste_map.fit_bounds(
        all_points,
        padding=(25, 25),
        max_zoom=13
    )

    folium.LayerControl().add_to(waste_map)

    return waste_map
