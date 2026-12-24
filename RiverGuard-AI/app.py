
"""
RIVERGUARD AI
Environmental Intelligence Platform
Technocrats Institute of Technology, Bhopal
Developed by Ritesh Kumar Singh
"""

from pathlib import Path

import streamlit as st

# ============================================================
# 1. PROJECT PATHS
# ============================================================

BASE_DIR = Path(__file__).resolve().parent
ASSETS_DIR = BASE_DIR / "assets"
CSS_FILE = ASSETS_DIR / "style.css"

# ============================================================
# 2. PAGE CONFIGURATION
# Must be the first Streamlit command
# ============================================================

st.set_page_config(
    page_title="RiverGuard AI | Water Intelligence",
    page_icon="💧",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ============================================================
# 3. IMPORT EXISTING PROJECT MODULES
# ============================================================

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
# 4. LOAD CUSTOM DESIGN SYSTEM
# ============================================================

def load_custom_css():
    """Load CSS reliably from the project assets directory."""

    if CSS_FILE.exists():
        css = CSS_FILE.read_text(encoding="utf-8")

        st.markdown(
            f"<style>\n{css}\n</style>",
            unsafe_allow_html=True,
        )
    else:
        st.warning(
            f"Custom stylesheet not found: {CSS_FILE}"
        )


load_custom_css()

# ============================================================
# 5. PLOTLY THEME
# ============================================================

register_plotly_template()

# ============================================================
# 6. LOAD DATASET
# ============================================================

@st.cache_data(show_spinner="Loading Madhya Pradesh water-quality data...")
def get_dataset():
    return load_dataset()


df = get_dataset()
schema = infer_schema(df)

# ============================================================
# 7. NAVIGATION CONFIGURATION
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

PAGE_ICONS = {
    "Dashboard": "◫",
    "Monitoring Stations": "⌖",
    "Dataset Explorer": "▤",
    "Data Quality": "✓",
    "Water Analytics": "⌁",
    "ML Laboratory": "⚙",
    "Anomaly Detection": "◈",
    "Early Warning": "⚠",
    "Reports": "▧",
    "About RiverGuard AI": "ⓘ",
}

# ============================================================
# 8. SIDEBAR BRANDING
# ============================================================

with st.sidebar:

    st.markdown(
        """
        <div class="rg-sidebar-brand">
            <div style="
                font-size: 2rem;
                margin-bottom: 8px;
            ">💧</div>

            <p class="rg-sidebar-title">
                RIVERGUARD AI
            </p>

            <div class="rg-sidebar-sub">
                ENVIRONMENTAL INTELLIGENCE
            </div>

            <div style="
                color:#A9C8CE;
                font-size:0.75rem;
                margin-top:12px;
            ">
                Madhya Pradesh • India
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown(
        """
        <div style="
            color:#78DAD2;
            font-size:0.68rem;
            font-weight:700;
            letter-spacing:0.13em;
            margin:15px 0 8px;
        ">
            MAIN NAVIGATION
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Navigation state
    if "active_page" not in st.session_state:
        st.session_state.active_page = "Dashboard"

    page_names = list(PAGES.keys())

    selected = st.radio(
        "Navigation",
        options=page_names,
        index=page_names.index(
            st.session_state.active_page
        ),
        format_func=lambda page: (
            f"{PAGE_ICONS[page]}   {page}"
        ),
        label_visibility="collapsed",
        key="riverguard_navigation",
    )

    st.session_state.active_page = selected

    # ========================================================
    # SYSTEM HEALTH
    # ========================================================

    health = get_system_health()

    healthy_count = sum(
        bool(status) for status in health.values()
    )

    total_checks = len(health)

    st.markdown(
        """
        <div style="
            color:#78DAD2;
            font-size:0.68rem;
            font-weight:700;
            letter-spacing:0.13em;
            margin:25px 0 10px;
        ">
            SYSTEM STATUS
        </div>
        """,
        unsafe_allow_html=True,
    )

    status_rows = ""

    for label, status in health.items():

        dot_color = "#4ED5A1" if status else "#F87171"

        status_text = "READY" if status else "MISSING"

        status_rows += f"""
        <div class="rg-status-row">
            <span>
                <span style="
                    display:inline-block;
                    height:7px;
                    width:7px;
                    border-radius:50%;
                    background:{dot_color};
                    margin-right:8px;
                "></span>
                {label}
            </span>

            <span style="
                font-size:0.68rem;
                font-weight:700;
            ">
                {status_text}
            </span>
        </div>
        """

    st.markdown(
        f"""
        <div class="rg-status-bar">

            <div style="
                font-size:0.8rem;
                font-weight:700;
                margin-bottom:10px;
            ">
                Infrastructure Health
            </div>

            {status_rows}

            <div style="
                height:5px;
                background:rgba(255,255,255,.12);
                border-radius:10px;
                margin-top:12px;
                overflow:hidden;
            ">
                <div style="
                    width:{(healthy_count / max(total_checks, 1)) * 100:.1f}%;
                    height:100%;
                    background:#4ED5A1;
                    border-radius:10px;
                "></div>
            </div>

            <div style="
                font-size:0.7rem;
                color:#A9C8CE;
                margin-top:7px;
            ">
                {healthy_count}/{total_checks} components available
            </div>

        </div>
        """,
        unsafe_allow_html=True,
    )

    # ========================================================
    # SIDEBAR FOOTER
    # ========================================================

    st.markdown(
        f"""
        <div class="rg-sidebar-footer">

            <div style="
                color:#78DAD2;
                font-weight:700;
                margin-bottom:8px;
            ">
                PROJECT INFORMATION
            </div>

            <strong>{BRAND['institution']}</strong>

            <div style="margin-top:8px;">
                {BRAND['department']}
            </div>

            <div style="
                margin-top:12px;
                color:#D2E5E8;
            ">
                Developed by
                <strong>{BRAND['developer']}</strong>
            </div>

            <div style="
                margin-top:15px;
                font-size:0.65rem;
                color:#86A7AE;
            ">
                RIVERGUARD AI • MP WATER INTELLIGENCE
            </div>

        </div>
        """,
        unsafe_allow_html=True,
    )

# ============================================================
# 9. MAIN CONTENT HEADER
# ============================================================

st.markdown(
    f"""
    <div style="
        display:flex;
        justify-content:space-between;
        align-items:center;
        flex-wrap:wrap;
        gap:10px;
        margin-bottom:15px;
    ">

        <div style="
            color:#087F8C;
            font-size:0.75rem;
            font-weight:800;
            letter-spacing:0.12em;
            text-transform:uppercase;
        ">
            WATER INTELLIGENCE PLATFORM
        </div>

        <div style="
            color:#71838A;
            font-size:0.75rem;
        ">
            {BRAND['scope']}
        </div>

    </div>
    """,
    unsafe_allow_html=True,
)

# ============================================================
# 10. DATA AVAILABILITY CHECK
# ============================================================

if df.empty:

    st.markdown(
        """
        <div class="rg-hero">
            <div class="rg-hero-badge">
                DATA SYSTEM
            </div>

            <h1>RiverGuard AI</h1>

            <p class="rg-hero-subtitle">
                Intelligent river water-quality monitoring
                and environmental data analysis.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.error(
        "No dataset was found. Please verify the CSV files "
        "inside data/processed or data/raw."
    )

    st.stop()

# ============================================================
# 11. ACTIVE PAGE RENDERING
# ============================================================

active_page = st.session_state.active_page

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
        "Please check the page module and its dependencies. "
        "Your original dataset and model files have not been modified."
    )

# ============================================================
# 12. FOOTER
# ============================================================

st.markdown(
    """
    <div style="
        margin-top:40px;
        padding:18px 5px;
        border-top:1px solid rgba(120,145,150,.25);
        text-align:center;
        color:#71838A;
        font-size:0.73rem;
        line-height:1.8;
    ">
        <strong style="color:#087F8C;">
            RIVERGUARD AI
        </strong>
        &nbsp; • &nbsp;
        Environmental Intelligence Platform

        <br>

        Technocrats Institute of Technology, Bhopal
        &nbsp; • &nbsp;
        Developed by Ritesh Kumar Singh

        <br>

        Statistical anomaly screening is not confirmation
        of river contamination.
    </div>
    """,
    unsafe_allow_html=True,
)
