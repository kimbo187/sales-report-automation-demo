"""
Sales Report Automation Demo

This script reads a synthetic Excel file, creates summary tables, and exports
a reporting workbook. It is intentionally generic and does not contain any
private company data, customer data, internal logic, or production credentials.
"""

from pathlib import Path
import pandas as pd


def load_sales_data(input_path: str | Path) -> pd.DataFrame:
    """Load sales data from an Excel file."""
    df = pd.read_excel(input_path)
    required_columns = {"Order ID", "Date", "Seller", "Project", "Region", "Status", "Revenue"}
    missing = required_columns.difference(df.columns)

    if missing:
        raise ValueError(f"Missing required columns: {sorted(missing)}")

    df["Date"] = pd.to_datetime(df["Date"])
    df["Revenue"] = pd.to_numeric(df["Revenue"], errors="coerce").fillna(0)

    return df


def build_summary(df: pd.DataFrame, group_col: str) -> pd.DataFrame:
    """Create a summary table grouped by seller, project, or region."""
    grouped_rows = []

    for value, group in df.groupby(group_col):
        gross_sales = group["Status"].isin(["Sold", "Saved"]).sum()
        cancelled = (group["Status"] == "Cancelled").sum()
        rejected = (group["Status"] == "Rejected").sum()
        saved = (group["Status"] == "Saved").sum()
        net_sales = gross_sales
        revenue = group.loc[group["Status"].isin(["Sold", "Saved"]), "Revenue"].sum()

        denominator = gross_sales + cancelled + rejected
        hit_rate = net_sales / denominator if denominator else 0

        grouped_rows.append({
            group_col: value,
            "Gross Sales": gross_sales,
            "Cancelled": cancelled,
            "Rejected": rejected,
            "Saved": saved,
            "Net Sales": net_sales,
            "Revenue": revenue,
            "Hit Rate": hit_rate,
        })

    return pd.DataFrame(grouped_rows).sort_values(by="Net Sales", ascending=False)


def generate_report(input_path: str | Path, output_path: str | Path) -> None:
    """Generate an Excel report with raw data and summary sheets."""
    df = load_sales_data(input_path)
    seller_summary = build_summary(df, "Seller")
    project_summary = build_summary(df, "Project")
    region_summary = build_summary(df, "Region")

    with pd.ExcelWriter(output_path, engine="openpyxl") as writer:
        df.to_excel(writer, sheet_name="Raw Data", index=False)
        seller_summary.to_excel(writer, sheet_name="Seller Summary", index=False)
        project_summary.to_excel(writer, sheet_name="Project Summary", index=False)
        region_summary.to_excel(writer, sheet_name="Region Summary", index=False)


if __name__ == "__main__":
    generate_report(
        input_path=Path("data/sample_sales_data.xlsx"),
        output_path=Path("data/generated_sales_report.xlsx"),
    )
    print("Report generated: data/generated_sales_report.xlsx")
