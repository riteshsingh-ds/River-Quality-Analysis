import io
import json
import pandas as pd
import streamlit as st
from components.ui import render_section_header
from components.data_adapter import load_reports


def render(df, schema):
    render_section_header("Reports & Exports", "Download active datasets and verified report bundles.")
    if not df.empty:
        st.download_button(
            "Download Cleaned Dataset (CSV)",
            data=df.to_csv(index=False).encode("utf-8"),
            file_name="riverguard_cleaned_dataset.csv",
            mime="text/csv",
        )
        buf = io.BytesIO()
        with pd.ExcelWriter(buf, engine="openpyxl") as writer:
            df.to_excel(writer, index=False, sheet_name="Dataset")
        st.download_button(
            "Download Cleaned Dataset (Excel .xlsx)",
            data=buf.getvalue(),
            file_name="riverguard_cleaned_dataset.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        )

    reports = load_reports()
    if "dataset_summary.json" in reports:
        st.download_button(
            "Download Dataset Summary (JSON)",
            data=json.dumps(reports["dataset_summary.json"], indent=2).encode("utf-8"),
            file_name="dataset_summary.json",
            mime="application/json",
        )
