
import streamlit as st
import pandas as pd
from modules.report_generator import generate_collection_report
from modules.environmental_impact import calculate_environmental_impact
from datetime import datetime
from modules.sensor_simulation import generate_dustbin_data
from modules.waste_analysis import analyze_waste
from modules.route_optimizer import optimize_route
from modules.map_visualization import create_waste_map
from streamlit_folium import st_folium


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Smart Waste Collection System",
    page_icon="♻️",
    layout="wide"
)


# ==========================================
# CUSTOM CSS
# ==========================================

st.markdown("""
<style>
[data-testid="stMetricLabel"] {
    font-size: 14px !important;
}

[data-testid="stMetricValue"] {
    font-size: 28px !important;
}

[data-testid="stMetric"] {
    min-width: 0;
    overflow-wrap: anywhere;
}
/* Main application */
.stApp {
    background-color: #F7FAF8;
}

/* Main content spacing */
.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
}

/* Main headings */
h1 {
    color: #174D38 !important;
    font-weight: 750 !important;
}

h2, h3 {
    color: #225C43 !important;
    font-weight: 650 !important;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #EAF3ED;
}

[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2 {
    color: #174D38 !important;
}

/* Metric cards */
[data-testid="stMetric"] {
    background-color: #FFFFFF;
    border: 1px solid #DCE9DF;
    padding: 20px;
    border-radius: 14px;
    box-shadow: 0 2px 8px rgba(20, 70, 45, 0.05);
}

/* Buttons */
.stButton > button,
.stDownloadButton > button {
    background-color: #247A50;
    color: white;
    border: none;
    border-radius: 9px;
    font-weight: 600;
    padding: 10px 16px;
}

.stButton > button:hover,
.stDownloadButton > button:hover {
    background-color: #185D3B;
    color: white;
    border: none;
}

/* Data tables */
[data-testid="stDataFrame"] {
    border: 1px solid #DCE9DF;
    border-radius: 10px;
}

/* Dividers */
hr {
    border-color: #DCE9DF;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# HEADER
# ==========================================

st.title("♻️ Smart Waste Collection Routing System")

st.markdown(
    "### Intelligent Waste Monitoring and Collection Management"
)

st.caption(
    "Smart waste monitoring using simulated IoT sensor readings"
)

st.divider()


# ==========================================
# SIDEBAR
# ==========================================

st.sidebar.title("♻️ Smart Waste")

st.sidebar.caption("Waste Management Platform")

page = st.sidebar.radio(
    "NAVIGATION",
    [
        "Dashboard",
        "Dustbin Monitoring",
        "Collection Route",
        "Waste Map",
        "Environmental Impact",
        "Collection History",
        "Download Reports",
        "About System"
    ]
)

if st.sidebar.button("🔄 Refresh Sensor Data", use_container_width=True):

    st.session_state["dustbin_data"] = generate_dustbin_data()
    st.rerun()


st.sidebar.divider()

st.sidebar.success("System Status: Online")

st.sidebar.caption(
    "Data Source: Simulated IoT Sensor Readings"
)


# ==========================================
# GENERATE AND STORE DATA
# ==========================================

if "dustbin_data" not in st.session_state:

    st.session_state["dustbin_data"] = generate_dustbin_data()

df = st.session_state["dustbin_data"]

stats = analyze_waste(df)

route_df, total_distance = optimize_route(df)
# Initialize collection history
if "collection_history" not in st.session_state:
    st.session_state["collection_history"] = []


# ==========================================
# DASHBOARD
# ==========================================

if page == "Dashboard":

    st.subheader("📊 Waste Monitoring Dashboard")

    col1, col2, col3, col4 = st.columns(
    [1, 1.2, 1, 1.2]
    )

    col1.metric(
        "Total Dustbins",
        stats["total_bins"]
    )

    col2.metric(
        "Collection Required",
        stats["collection_required"]
    )

    col3.metric(
        "Nearly Full",
        stats["nearly_full"]
    )

    col4.metric(
        "Average Fill Level",
        f'{stats["average_fill"]}%'
    )

    st.divider()
    left, right = st.columns([1, 1])
    

    with left:

        st.subheader("Dustbin Fill Level Analysis")

        st.bar_chart(
            df.set_index("Bin_ID")["Fill_Level"]
        )

    with right:

        st.subheader("Dustbin Status Distribution")

        status_data = (
            df["Status"]
            .value_counts()
            .rename_axis("Status")
            .reset_index(name="Count")
        )

        st.bar_chart(
            status_data.set_index("Status")
        )

    st.divider()

    st.subheader("🚨 Collection Alerts")

    alerts = df[df["Fill_Level"] >= 80]

    if not alerts.empty:

        for _, row in alerts.iterrows():

            st.error(
                f'{row["Bin_ID"]} - {row["Location"]}: '
                f'{row["Fill_Level"]}% full'
            )

    else:

        st.success("No urgent collection required.")

    st.divider()

    st.subheader("Dustbin Monitoring Overview")

    st.dataframe(
        df[
            [
                "Bin_ID",
                "Location",
                "Fill_Level",
                "Status",
                "Last_Updated"
            ]
        ],
        use_container_width=True,
        hide_index=True
    )


# ==========================================
# DUSTBIN MONITORING
# ==========================================

elif page == "Dustbin Monitoring":

    st.subheader("🗑️ Individual Dustbin Monitoring")

    selected_bin = st.selectbox(
        "Select Dustbin",
        df["Bin_ID"].tolist()
    )

    bin_info = df[
        df["Bin_ID"] == selected_bin
    ].iloc[0]

    st.markdown(f"### {bin_info['Location']}")

    col1, col2 = st.columns(2)

    col1.metric(
        "Fill Level",
        f'{bin_info["Fill_Level"]}%'
    )

    col2.metric(
        "Dustbin Capacity",
        f'{bin_info["Capacity_Litres"]} Litres'
    )

    st.progress(
        int(bin_info["Fill_Level"])
    )

    st.write("**Current Status:**", bin_info["Status"])

    st.write("**Last Updated:**", bin_info["Last_Updated"])

    if bin_info["Fill_Level"] >= 80:

        st.error("Immediate collection recommended.")

    elif bin_info["Fill_Level"] >= 50:

        st.warning("Dustbin is nearly full.")

    else:

        st.success("Dustbin condition is normal.")


# ==========================================
# COLLECTION ROUTE
# ==========================================

elif page == "Collection Route":

    st.subheader("🚛 Optimized Waste Collection Route")

    st.write(
        "The system selects dustbins with fill levels "
        "of 80% or above and calculates an efficient "
        "collection sequence using the Nearest Neighbour algorithm."
    )

    col1, col2 = st.columns(2)

    col1.metric(
        "Bins to Collect",
        len(route_df)
    )

    col2.metric(
        "Estimated Route Distance",
        f"{total_distance} km"
    )

    st.divider()

    if not route_df.empty:

        st.subheader("Recommended Collection Sequence")

        st.dataframe(
            route_df[
                [
                    "Collection_Order",
                    "Bin_ID",
                    "Location",
                    "Fill_Level",
                    "Distance_From_Previous_KM"
                ]
            ],
            use_container_width=True,
            hide_index=True
        )
        

        st.info(
            "The route distance is an approximate "
            "straight-line estimate, not actual road distance."
        )
        st.divider()

        st.subheader("Complete Collection Operation")

        st.write(
            "After the collection team completes the "
            "planned route, record the operation here."
        )

        if st.button(
            "✅ Mark Collection as Completed",
            use_container_width=True
        ):

            history_entry = {
                "Collection_ID": (
                    f"COL-{len(st.session_state['collection_history']) + 1:03d}"
                ),
                "Date_Time": datetime.now().strftime(
                    "%Y-%m-%d %H:%M:%S"
                ),
                "Bins_Collected": len(route_df),
                "Route_Distance_KM": total_distance,
                "Dustbins": ", ".join(route_df["Bin_ID"].tolist())
            }

            st.session_state["collection_history"].append(
                history_entry
            )

            st.success(
                "Collection operation recorded successfully!"
            )

    else:

        st.success(
            "No dustbins currently require collection."
        )


# ==========================================
# WASTE MAP
# ==========================================

elif page == "Waste Map":

    st.subheader("📍 Bengaluru Waste Monitoring Map")

    st.write(
        "Explore dustbin locations, fill levels "
        "and the optimized collection route."
    )

    waste_map = create_waste_map(
        df,
        route_df
    )

    st_folium(
        waste_map,
        width=None,
        height=600,
        returned_objects=[]
    )

    st.markdown("""
    **Map Legend**

    🟢 Normal Dustbins

    🟠 Nearly Full Dustbins

    🔴 Collection Required

    🔵 Collection Route and Depot
    """)

# ==========================================
# ENVIRONMENTAL IMPACT
# ==========================================

elif page == "Environmental Impact":

    st.subheader("🌱 Environmental Impact Analysis")

    impact = calculate_environmental_impact(
        df,
        total_distance
    )

    st.write(
        "Estimated environmental benefits of optimized "
        "waste collection compared with separate depot "
        "round trips for each selected bin."
    )

    # MAIN METRICS

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Distance Saved",
        f'{impact["distance_saved"]} km'
    )

    col2.metric(
        "Fuel Saved",
        f'{impact["fuel_saved"]} Litres'
    )

    col3.metric(
        "CO₂ Emissions Avoided",
        f'{impact["co2_avoided"]} kg'
    )

    st.divider()

    # DISTANCE COMPARISON

    st.subheader("🚛 Route Distance Comparison")

    distance_chart = pd.DataFrame({
        "Route Type": [
            "Separate Depot Trips",
            "Optimized Route"
        ],
        "Distance (km)": [
            impact["baseline_distance"],
            impact["optimized_distance"]
        ]
    })

    st.bar_chart(
        distance_chart.set_index("Route Type")
    )

    st.divider()

    # FUEL COMPARISON

    st.subheader("⛽ Estimated Fuel Consumption")

    fuel_chart = pd.DataFrame({
        "Route Type": [
            "Separate Depot Trips",
            "Optimized Route"
        ],
        "Fuel (Litres)": [
            impact["baseline_fuel"],
            impact["optimized_fuel"]
        ]
    })

    st.bar_chart(
        fuel_chart.set_index("Route Type")
    )

    st.divider()

    # EMISSION COMPARISON

    st.subheader("🌍 CO₂ Emission Comparison")

    emission_chart = pd.DataFrame({
        "Route Type": [
            "Separate Depot Trips",
            "Optimized Route"
        ],
        "CO2 Emissions (kg)": [
            impact["baseline_emissions"],
            impact["optimized_emissions"]
        ]
    })

    st.bar_chart(
        emission_chart.set_index("Route Type")
    )

    st.divider()

    # ASSUMPTIONS

    st.subheader("Calculation Assumptions")

    st.info("""
    - Vehicle mileage: 8 km per litre of diesel.
    - Diesel emission factor: 2.68 kg CO₂ per litre.
    - Baseline: Separate depot round trips for each
      dustbin requiring collection.
    - Optimized distance: Distance calculated by our
      Nearest Neighbour algorithm.
    - All values are illustrative estimates based on
      simulated data, not actual field measurements.
    """)
# ==========================================
# COLLECTION HISTORY
# ==========================================

elif page == "Collection History":

    st.subheader("📋 Waste Collection History")

    history = st.session_state["collection_history"]

    if history:

        history_df = pd.DataFrame(history)

        col1, col2 = st.columns(2)

        col1.metric(
            "Completed Operations",
            len(history_df)
        )

        col2.metric(
            "Total Bins Collected",
            int(history_df["Bins_Collected"].sum())
        )

        st.divider()

        st.subheader("Collection Records")

        st.dataframe(
            history_df,
            use_container_width=True,
            hide_index=True
        )

    else:

        st.info(
            "No collection operations recorded yet. "
            "Visit Collection Route and mark an operation "
            "as completed to create your first record."
        )

# ==========================================
# DOWNLOAD REPORTS
# ==========================================

elif page == "Download Reports":

    st.subheader("📥 Download Waste Management Reports")

    st.write(
        "Generate and download reports containing "
        "dustbin monitoring data, collection routes "
        "and collection history."
    )

    # Generate reports
    dustbin_report, route_report = generate_collection_report(
        df,
        route_df
    )

    st.divider()

    # Dustbin report
    st.subheader("🗑️ Dustbin Monitoring Report")

    st.dataframe(
        dustbin_report,
        use_container_width=True,
        hide_index=True
    )

    st.download_button(
        label="📥 Download Dustbin Report",
        data=dustbin_report.to_csv(index=False),
        file_name="dustbin_monitoring_report.csv",
        mime="text/csv",
        use_container_width=True
    )

    st.divider()

    # Route report
    st.subheader("🚛 Collection Route Report")

    st.dataframe(
        route_report,
        use_container_width=True,
        hide_index=True
    )

    st.download_button(
        label="📥 Download Route Report",
        data=route_report.to_csv(index=False),
        file_name="collection_route_report.csv",
        mime="text/csv",
        use_container_width=True
    )

    st.divider()

    # History report
    st.subheader("📋 Collection History Report")

    history_df = pd.DataFrame(
        st.session_state["collection_history"]
    )

    if not history_df.empty:

        st.dataframe(
            history_df,
            use_container_width=True,
            hide_index=True
        )

        st.download_button(
            label="📥 Download Collection History",
            data=history_df.to_csv(index=False),
            file_name="collection_history_report.csv",
            mime="text/csv",
            use_container_width=True
        )

    else:

        st.info(
            "No collection history available yet. "
            "Complete a simulated collection operation first."
        )


# ==========================================
# ABOUT SYSTEM
# ==========================================

elif page == "About System":

    st.subheader("About the Project")

    st.write("""
    Smart Waste Collection Routing System is a
    software-based environmental solution designed
    to improve garbage collection efficiency.

    It uses simulated IoT sensor readings to monitor
    dustbin fill levels, identify bins requiring
    collection and generate optimized collection routes.
    """)

    st.subheader("Technologies Used")

    st.write("""
    - Python
    - Streamlit
    - Pandas
    - NumPy
    - Folium
    - GIS
    - Simulated IoT Sensor Data
    - Nearest Neighbour Route Optimization
    """)

    st.info(
        "This is a software prototype. Sensor readings "
        "are simulated and no physical IoT hardware is used."
    )

    st.subheader("Environmental Benefits")

    st.write("""
    1. Reduces overflowing dustbins.
    2. Helps reduce unnecessary vehicle trips.
    3. Saves fuel through efficient route planning.
    4. Improves public hygiene.
    5. Supports sustainable waste management.
    """)
