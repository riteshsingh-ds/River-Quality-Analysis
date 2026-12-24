"""RIVERGUARD AI — Main Application Entry Point."""

from pathlib import Path
import streamlit as st

from components.theme import BRAND, register_plotly_template
from components.data_adapter import load_dataset, infer_schema, get_system_health
from views import (
    dashboard,
    stations,
    explorer,
    data_quality,
    analytics,
    ml_lab,
    anomaly_detection,
    early_warning,
    reports,
    about,
)

st.set_page_config(
    page_title=f"{BRAND['name']} | Environmental Intelligence Platform",
    page_icon="💧",
    layout="wide",
    initial_sidebar_state="expanded",
)

register_plotly_template()
css_path = Path("assets/style.css")
if css_path.exists():
    st.markdown(f"<style>{css_path.read_text(encoding='utf-8')}</style>", unsafe_allow_html=True)

df = load_dataset()
schema = infer_schema(df)

with st.sidebar:
    st.markdown(
        f"""
        <div class="rg-sidebar-brand">
            <p class="rg-sidebar-title">◈ {BRAND['name']}</p>
            <div class="rg-sidebar-sub">MP Water Intelligence</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    PAGES = {
        "Dashboard": dashboard.render,
        "Monitoring Stations": stations.render,
        "Dataset Explorer": explorer.render,
        "Data Quality": data_quality.render,
        "Water Analytics": analytics.render,
        "ML Laboratory": ml_lab.render,
        "Anomaly Detection": anomaly_detection.render,
        "Early Warning": early_warning.render,
        "Reports": reports.render,
        "About RiverGuard AI": about.render,
    }

    if "active_page" not in st.session_state:
        st.session_state["active_page"] = "Dashboard"

    selected = st.radio(
        "Navigation",
        options=list(PAGES.keys()),
        index=list(PAGES.keys()).index(st.session_state["active_page"]),
        label_visibility="collapsed",
    )
    st.session_state["active_page"] = selected

    health = get_system_health()
    rows_html = "".join(
        f'<div class="rg-status-row"><span><span class="rg-dot {"" if ok else "offline"}"></span>{label}</span>'
        f'<span>{"OK" if ok else "Missing"}</span></div>'
        for label, ok in health.items()
    )
    st.markdown(f'<div class="rg-status-bar">{rows_html}</div>', unsafe_allow_html=True)

    st.markdown(
        f"""
        <div class="rg-sidebar-footer">
            <strong>{BRAND['institution']}</strong><br/>
            {BRAND['department']}<br/>
            Developed by {BRAND['developer']}
        </div>
        """,
        unsafe_allow_html=True,
    )

PAGES[st.session_state["active_page"]](df, schema)
