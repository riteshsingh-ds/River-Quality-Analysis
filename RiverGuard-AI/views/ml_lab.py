import numpy as np
import streamlit as st
from components.data_adapter import load_ec_model, load_reports
from components.ui import render_section_header, render_alert_card


def render(df, schema):
    render_section_header(
        "ML Laboratory",
        "Real artifact inspection for models/ec_anomaly.joblib and data/reports/model_evaluation.json",
    )
    reports = load_reports()
    model = load_ec_model()

    col_left, col_right = st.columns([1.2, 1])

    with col_left:
        st.markdown("#### Evaluation Metrics (Verified JSON)")
        if "model_evaluation.json" in reports:
            st.json(reports["model_evaluation.json"])
        else:
            st.info("`data/reports/model_evaluation.json` not found.")

    with col_right:
        st.markdown("#### Live EC Anomaly Screener")
        if model is None:
            st.warning("`models/ec_anomaly.joblib` not found.")
        else:
            ec_val = st.number_input("Test Conductivity (EC)", min_value=0.0, value=450.0, step=10.0)
            if st.button("Run Screening", type="primary", use_container_width=True):
                try:
                    pred = model.predict(np.array([[ec_val]]))[0]
                    is_anom = (pred == -1)
                    render_alert_card(
                        "Statistical Anomaly Flagged" if is_anom else "Within Expected Baseline",
                        f"Input EC: {ec_val:.1f} | Raw output: {pred}",
                        "Screened using ec_anomaly.joblib. Remember: statistical flags require lab verification.",
                        severity="high" if is_anom else "low",
                    )
                except Exception as e:
                    st.error(f"Model expects a different feature shape: {e}")
