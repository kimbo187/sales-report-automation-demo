"""
Helper functions for sales report summaries.
"""

import pandas as pd


def calculate_kpis(df: pd.DataFrame) -> dict:
    """Calculate overall KPI values from a sales dataframe."""
    gross_sales = df["Status"].isin(["Sold", "Saved"]).sum()
    cancelled = (df["Status"] == "Cancelled").sum()
    rejected = (df["Status"] == "Rejected").sum()
    saved = (df["Status"] == "Saved").sum()
    net_sales = gross_sales
    revenue = df.loc[df["Status"].isin(["Sold", "Saved"]), "Revenue"].sum()

    denominator = gross_sales + cancelled + rejected
    hit_rate = net_sales / denominator if denominator else 0

    return {
        "gross_sales": int(gross_sales),
        "cancelled": int(cancelled),
        "rejected": int(rejected),
        "saved": int(saved),
        "net_sales": int(net_sales),
        "revenue": float(revenue),
        "hit_rate": float(hit_rate),
    }
