
import pandas as pd


def generate_collection_report(df, route_df):

    report_columns = [
        "Bin_ID",
        "Location",
        "Fill_Level",
        "Status",
        "Last_Updated"
    ]

    dustbin_report = df[report_columns].copy()

    if route_df is not None and not route_df.empty:

        route_report = route_df[
            [
                "Collection_Order",
                "Bin_ID",
                "Location",
                "Fill_Level",
                "Distance_From_Previous_KM"
            ]
        ].copy()

    else:

        route_report = pd.DataFrame(
            columns=[
                "Collection_Order",
                "Bin_ID",
                "Location",
                "Fill_Level",
                "Distance_From_Previous_KM"
            ]
        )

    return dustbin_report, route_report
