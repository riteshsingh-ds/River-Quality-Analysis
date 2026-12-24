"""Reusable UI components for RiverGuard AI."""

import streamlit as st
from components.theme import BRAND


def render_hero(bg_image_url: str = "") -> None:
    style = (
        f"background-image: linear-gradient(120deg, rgba(11,23,38,0.92) 0%, "
        f"rgba(16,42,58,0.82) 55%, rgba(8,127,140,0.52) 100%), url('{bg_image_url}');"
        f"background-size: cover; background-position: center;"
        if bg_image_url else ""
    )
    st.markdown(
        f"""
        <div class="rg-hero" style="{style}">
            <div class="rg-hero-badge">Environmental Intelligence Platform &bull; {BRAND['scope']}</div>
            <h1>{BRAND['name']}</h1>
            <div class="rg-hero-subtitle">
                {BRAND['full_title']}. Built for transparent monitoring-data quality screening,
                geospatial inspection, and statistical anomaly detection across Madhya Pradesh.
            </div>
            <div class="rg-hero-meta">
                {BRAND['institution']} &bull; Dept. of {BRAND['department']} &bull; Developed by {BRAND['developer']}
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_kpi_card(label: str, value: str, context: str, icon: str = "") -> None:
    prefix = f"{icon} " if icon else ""
    st.markdown(
        f"""
        <div class="rg-kpi-card">
            <div class="rg-kpi-label">{prefix}{label}</div>
            <div class="rg-kpi-value">{value}</div>
            <div class="rg-kpi-context">{context}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_section_header(title: str, subtitle: str = "") -> None:
    sub_html = f"<p>{subtitle}</p>" if subtitle else ""
    st.markdown(
        f"""
        <div class="rg-section-header">
            <h3>{title}</h3>
            {sub_html}
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_alert_card(title: str, meta: str, body: str, severity: str = "low") -> None:
    sev_class = severity.lower() if severity.lower() in {"high", "medium"} else ""
    st.markdown(
        f"""
        <div class="rg-alert {sev_class}">
            <div class="rg-alert-title">{title}</div>
            <div class="rg-alert-meta">{meta}</div>
            <div style="font-size:0.82rem; color:#334155; margin-top:0.35rem;">{body}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
