import streamlit as st
from components.theme import BRAND
from components.ui import render_section_header


def render(df, schema):
    render_section_header("About RiverGuard AI", BRAND["full_title"])
    st.markdown(
        f"""
        **Institution:** {BRAND['institution']}  
        **Department:** {BRAND['department']}  
        **Developer:** {BRAND['developer']}  
        **Scope:** {BRAND['scope']}

        ### Scientific Limitations
        - Statistical anomalies flagged by `ec_anomaly.joblib` indicate unusual sensor or tabular readings, **not** laboratory-confirmed contamination.
        - River names are never inferred from coordinates unless explicitly verified in source data.
        """
    )
