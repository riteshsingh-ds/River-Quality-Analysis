import pandas as pd
import plotly.express as px
import streamlit as st
from components.ui import render_section_header, render_kpi_card
from components.data_adapter import load_reports
from components.theme import PALETTE


def render(df, schema):
    render_section_header("Data Quality Monitor", "Missingness, duplicates, invalid records, and outlier reports.")
    if df.empty:
        st.info("No dataset loaded.")
        return

    total_cells = df.size
    missing_cells = int(df.isna().sum().sum())
    dup_rows = int(df.duplicated().sum())

    c1, c2, c3 = st.columns(3)
    with c1:
        render_kpi_card("Completeness", f"{100 - (missing_cells / max(total_cells, 1)) * 100:.1f}%", "Valid non-null cells")
    with c2:
        render_kpi_card("Missing Cells", f"{missing_cells:,}", f"Out of {total_cells:,} total cells")
    with c3:
        render_kpi_card("Duplicate Rows", f"{dup_rows:,}", "Exact row duplicates")

    miss_df = pd.DataFrame({
        "Column": df.columns,
        "Missing Count": df.isna().sum().values,
        "Missing (%)": (df.isna().mean() * 100).round(2).values,
    }).sort_values("Missing (%)", ascending=False)

    fig = px.bar(
        miss_df,
        x="Column",
        y="Missing (%)",
        title="Missing Value Percentage by Column",
        color_discrete_sequence=[PALETTE["ocean"]],
    )
    st.plotly_chart(fig, use_container_width=True)

    reports = load_reports()
    tabs = st.tabs(["Missingness Table", "Quality Report", "Invalid Values", "Duplicates", "Outliers"])
    with tabs[0]:
        st.dataframe(miss_df, use_container_width=True, hide_index=True)
    for idx, key in enumerate(
        ["data_quality_report.csv", "invalid_values.csv", "duplicate_report.csv", "outlier_report.csv"],
        start=1,
    ):
        with tabs[idx]:
            if key in reports:
                st.dataframe(reports[key], use_container_width=True, hide_index=True)
            else:
                st.info(f"`data/reports/{key}` not found.")
