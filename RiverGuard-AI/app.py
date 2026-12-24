
"""RIVERGUARD AI — Main Application Entry Point."""

from pathlib import Path
import textwrap

import streamlit as st

from components.theme import BRAND, register_plotly_template
from components.data_adapter import (
    load_dataset,
    infer_schema,
    get_system_health,
)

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


# ============================================================
# 1. PROJECT PATHS
# ============================================================

BASE_DIR = Path(__file__).resolve().parent
CSS_FILE = BASE_DIR / "assets" / "style.css"


# ============================================================
# 2. PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title=f"{BRAND['name']} | Water Intelligence",
    page_icon="💧",
    layout="wide",
    initial_sidebar_state="expanded",
)


# ============================================================
# 3. HTML RENDER HELPER
# ============================================================

def render_html(html):
    """Render HTML directly using Streamlit."""
    st.html(textwrap.dedent(html).strip())


# ============================================================
# 4. LOAD CUSTOM CSS
# ============================================================

def load_custom_css():
    """Load project stylesheet."""

    if not CSS_FILE.exists():
        st.warning(f"CSS file not found: {CSS_FILE}")
        return

    try:
        css = CSS_FILE.read_text(encoding="utf-8")
        st.html(f"<style>{css}</style>")

    except OSError as error:
        st.error(f"Unable to load stylesheet: {error}")


load_custom_css()


# ============================================================
# 5. PLOTLY THEME
# ============================================================

try:
    register_plotly_template()
except Exception as error:
    st.warning(f"Chart theme could not be loaded: {error}")


# ============================================================
# 6. LOAD DATASET
# ============================================================

try:
    df = load_dataset()

    if df is not None and not df.empty:
        schema = infer_schema(df)
    else:
        schema = {}

except Exception as error:
    df = None
    schema = {}
    st.error("Dataset loading failed.")
    st.exception(error)


# ============================================================
# 7. PAGE REGISTRY
# ============================================================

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


# ============================================================
# 8. SESSION STATE
# ============================================================

if "active_page" not in st.session_state:
    st.session_state["active_page"] = "Dashboard"


# ============================================================
# 9. SIDEBAR
# ============================================================

with st.sidebar:

    # Brand
    render_html(f"""
        <div class="rg-sidebar-brand">

            <div style="
                font-size:34px;
                margin-bottom:10px;
            ">
                💧
            </div>

            <p class="rg-sidebar-title">
                ◈ {BRAND['name']}
            </p>

            <div class="rg-sidebar-sub">
                MP WATER INTELLIGENCE
            </div>

            <div style="
                color:#A9C8CE;
                font-size:12px;
                margin-top:10px;
            ">
                Madhya Pradesh, India
            </div>

        </div>
    """)

    # Navigation heading
    render_html("""
        <div style="
            color:#78DAD2;
            font-size:11px;
            font-weight:800;
            letter-spacing:2px;
            margin:20px 0 12px;
        ">
            MAIN NAVIGATION
        </div>
    """)

    page_names = list(PAGES.keys())

    if st.session_state["active_page"] not in page_names:
        st.session_state["active_page"] = "Dashboard"

    selected_page = st.radio(
        "Navigation",
        options=page_names,
        index=page_names.index(st.session_state["active_page"]),
        label_visibility="collapsed",
        key="riverguard_navigation",
    )

    st.session_state["active_page"] = selected_page

    # System status
    render_html("""
        <div style="
            color:#78DAD2;
            font-size:11px;
            font-weight:800;
            letter-spacing:2px;
            margin:25px 0 12px;
        ">
            SYSTEM STATUS
        </div>
    """)

    try:
        health = get_system_health()

        if not isinstance(health, dict):
            health = {}

        status_rows = ""

        for label, status in health.items():
            is_ready = bool(status)

            status_rows += f"""
                <div class="rg-status-row">
                    <span>
                        <span class="rg-dot {
                            '' if is_ready else 'offline'
                        }"></span>
                        {label}
                    </span>
                    <span>
                        {"READY" if is_ready else "MISSING"}
                    </span>
                </div>
            """

        render_html(f"""
            <div class="rg-status-bar">

                <div style="
                    font-weight:700;
                    margin-bottom:12px;
                ">
                    Infrastructure Health
                </div>

                {status_rows}

            </div>
        """)

    except Exception as error:
        st.caption(f"System status unavailable: {error}")

    # Institution details
    render_html(f"""
        <div class="rg-sidebar-footer">

            <div style="
                color:#78DAD2;
                font-weight:800;
                margin-bottom:10px;
            ">
                PROJECT INFORMATION
            </div>

            <strong>{BRAND['institution']}</strong>

            <div style="margin-top:8px;">
                {BRAND['department']}
            </div>

            <div style="margin-top:12px;">
                Developed by
                <strong>{BRAND['developer']}</strong>
            </div>

            <div style="
                margin-top:15px;
                font-size:10px;
                color:#86A7AE;
            ">
                RIVERGUARD AI • MP WATER INTELLIGENCE
            </div>

        </div>
    """)


# ============================================================
# 10. MAIN HEADER
# ============================================================

render_html(f"""
    <div style="
        display:flex;
        justify-content:space-between;
        align-items:center;
        flex-wrap:wrap;
        gap:12px;
        margin-bottom:18px;
    ">

        <div style="
            color:#087F8C;
            font-size:11px;
            font-weight:800;
            letter-spacing:2px;
        ">
            ENVIRONMENTAL INTELLIGENCE PLATFORM
        </div>

        <div style="
            color:#71838A;
            font-size:12px;
        ">
            {BRAND['scope']}
        </div>

    </div>
""")


# ============================================================
# 11. DATA VALIDATION
# ============================================================

if df is None or df.empty:

    render_html("""
        <div class="rg-hero">

            <div class="rg-hero-badge">
                ENVIRONMENTAL INTELLIGENCE
            </div>

            <h1>RiverGuard AI</h1>

            <p class="rg-hero-subtitle">
                Intelligent river water-quality monitoring
                and environmental data analysis.
            </p>

        </div>
    """)

    st.error(
        "No dataset available. Check your data/raw "
        "and data/processed folders."
    )

    st.stop()


# ============================================================
# 12. PAGE RENDERING
# ============================================================

active_page = st.session_state["active_page"]

page_function = PAGES.get(
    active_page,
    dashboard.render,
)

try:
    page_function(df, schema)

except Exception as error:

    st.error(
        f"Unable to load the {active_page} page."
    )

    st.exception(error)

    st.info(
        "Check the corresponding view module "
        "and its function arguments."
    )


# ============================================================
# 13. FOOTER
# ============================================================

render_html(f"""
    <div style="
        margin-top:45px;
        padding:20px 5px;
        border-top:1px solid #DCE5EA;
        text-align:center;
        color:#71838A;
        font-size:12px;
        line-height:2;
    ">

        <strong style="color:#087F8C;">
            RIVERGUARD AI
        </strong>

        &nbsp; • &nbsp;
        Environmental Intelligence Platform

        <br>

        {BRAND['institution']}

        <br>

        Developed by {BRAND['developer']}

        <br>

        Statistical anomaly screening does not confirm
        actual river contamination.

    </div>
""")
