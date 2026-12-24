import streamlit as st
from components.ui import render_section_header, render_alert_card
from components.data_adapter import load_reports


def render(df, schema):
    render_section_header(
        "Early Warning",
        "Structured alert feed distinguishing statistical anomalies from confirmed contamination.",
    )
    reports = load_reports()
    out_df = reports.get("outlier_report.csv")
    if out_df is not None and not out_df.empty:
        for i, row in out_df.head(12).iterrows():
            render_alert_card(
                f"Statistical Outlier #{i + 1}",
                "Source: outlier_report.csv | Status: Needs Lab Verification",
                " | ".join(f"{k}: {v}" for k, v in row.head(5).items()),
                severity="medium",
            )
    else:
        render_alert_card(
            "No Active Outlier Feed",
            "Status: Nominal",
            "Run anomaly screening or add `data/reports/outlier_report.csv` to populate alerts.",
            severity="low",
        )
