
def analyze_waste(df):

    total_bins = len(df)

    collection_required = len(
        df[df["Fill_Level"] >= 80]
    )

    nearly_full = len(
        df[
            (df["Fill_Level"] >= 50) &
            (df["Fill_Level"] < 80)
        ]
    )

    normal_bins = len(
        df[df["Fill_Level"] < 50]
    )

    average_fill = round(
        df["Fill_Level"].mean(), 2
    )

    return {
        "total_bins": total_bins,
        "collection_required": collection_required,
        "nearly_full": nearly_full,
        "normal_bins": normal_bins,
        "average_fill": average_fill
    }
