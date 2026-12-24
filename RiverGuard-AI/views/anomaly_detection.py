import streamlit as st
from components.ui import render_section_header
from components.data_adapter import load_reports


def render(df, schema):
    render_section_header(
        "Anomaly Detection",
        "Statistical anomaly screening from dataset flags or data/reports/outlier_report.csv.",
    )
    reports = load_reports()
    if "outlier_report.csv" in reports:
        out_df = reports["outlier_report.csv"]
        st.caption(f"Loaded {len(out_df):,} flagged record(s) from outlier_report.csv")
        st.dataframe(out_df, use_container_width=True, hide_index=True)
        st.download_button(
            "Download Outlier Report CSV",
            data=out_df.to_csv(index=False).encode("utf-8"),
            file_name="riverguard_outlier_report.csv",
            mime="text/csv",
        )
    elif schema.get("anomaly") and not df.empty:
        a_col = schema["anomaly"]
        flagged = df[df[a_col].isin([-1, True, 1])]
        st.dataframe(flagged, use_container_width=True, hide_index=True)
    else:
        st.info("No anomaly column or outlier report found.")
