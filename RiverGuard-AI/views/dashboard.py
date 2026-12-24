import plotly.express as px
import streamlit as st
from components.ui import render_hero, render_kpi_card, render_section_header, render_alert_card
from components.data_adapter import compute_kpis
from components.theme import PALETTE


def render(df, schema):
    render_hero()
    if df.empty:
        st.warning("No dataset found. Place your CPCB MP CSV inside `data/processed/cleaned_dataset.csv`.")
        return

    kpis = compute_kpis(df, schema)
    c1, c2, c3, c4 = st.columns(4)
    with c1:
        render_kpi_card("Total Observations", kpis["observations"], "Raw monitoring records", "📊")
    with c2:
        render_kpi_card("Monitoring Stations", kpis["stations"], "Unique stations in dataset", "📍")
    with c3:
        render_kpi_card("Districts Covered", kpis["districts"], "Madhya Pradesh scope", "🗺️")
    with c4:
        render_kpi_card("Available Parameters", kpis["parameters"], "Numeric columns detected", "🧪")

    st.markdown("<div style='height: 0.75rem;'></div>", unsafe_allow_html=True)

    c5, c6, c7, c8 = st.columns(4)
    with c5:
        render_kpi_card("Valid Conductivity", kpis["conductivity"], "Non-null readings", "⚡")
    with c6:
        render_kpi_card("Valid Turbidity", kpis["turbidity"], "Non-null readings", "💧")
    with c7:
        render_kpi_card("Anomalies Flagged", kpis["anomalies"], "Statistical screening only", "⚠️")
    with c8:
        render_kpi_card("Dataset Coverage", kpis["coverage"], "Verified date span", "📅")

    st.markdown("<div style='height: 1rem;'></div>", unsafe_allow_html=True)
    left, right = st.columns([1.4, 1])

    with left:
        render_section_header("Parameter Snapshot", "Distribution of primary water-quality metrics")
        metric_col = schema.get("conductivity") or schema.get("turbidity")
        if metric_col:
            fig = px.histogram(
                df.dropna(subset=[metric_col]),
                x=metric_col,
                nbins=32,
                title=f"Distribution of {metric_col}",
                color_discrete_sequence=[PALETTE["teal"]],
            )
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("No conductivity or turbidity column detected for summary plotting.")

    with right:
        render_section_header("Data-Quality & Screening Status", "Automated summary from active dataset")
        missing_pct = (df.isna().sum().sum() / max(df.size, 1)) * 100
        dup_count = int(df.duplicated().sum())
        render_alert_card(
            "Dataset Completeness",
            f"Overall missingness: {missing_pct:.1f}%",
            "Missing cells are excluded from numeric distributions and flagged inside Data Quality Monitor.",
            severity="medium" if missing_pct > 15 else "low",
        )
        render_alert_card(
            "Duplicate Observation Check",
            f"{dup_count:,} exact duplicate row(s) detected",
            "Review duplicate records before retraining statistical or anomaly-detection models.",
            severity="medium" if dup_count > 0 else "low",
        )
        render_alert_card(
            "Scientific Disclaimer",
            "Statistical screening != confirmed contamination",
            "Flagged anomalies indicate unusual sensor or tabular values requiring laboratory verification.",
            severity="low",
        )
