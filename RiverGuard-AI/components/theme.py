"""Centralized design tokens and Plotly configuration for RiverGuard AI."""

import plotly.graph_objects as go
import plotly.io as pio

BRAND = {
    "name": "RIVERGUARD AI",
    "full_title": "Intelligent River Water Quality Forecasting & Contamination Early Warning System",
    "institution": "Technocrats Institute of Technology, Bhopal, Madhya Pradesh",
    "department": "Computer Science and Engineering — Data Science",
    "developer": "Ritesh Kumar Singh",
    "scope": "Madhya Pradesh, India",
}

PALETTE = {
    "navy": "#0B1726",
    "ocean": "#102A3A",
    "teal": "#087F8C",
    "cyan": "#39C6D6",
    "off_white": "#F5F8FA",
    "surface": "#FFFFFF",
    "slate": "#64748B",
    "text_dark": "#0F172A",
    "border": "#DCE5EA",
    "warning": "#D97706",
    "danger": "#DC2626",
    "success": "#059669",
}


def register_plotly_template() -> None:
    template = go.layout.Template(
        layout=go.Layout(
            font=dict(family="Inter, -apple-system, BlinkMacSystemFont, sans-serif", color=PALETTE["text_dark"], size=12),
            paper_bgcolor=PALETTE["surface"],
            plot_bgcolor=PALETTE["surface"],
            colorway=[PALETTE["teal"], PALETTE["ocean"], PALETTE["cyan"], "#1E4E68", "#475569", PALETTE["warning"]],
            margin=dict(l=48, r=24, t=56, b=48),
            title=dict(font=dict(size=15, color=PALETTE["navy"]), x=0.01, xanchor="left"),
            xaxis=dict(showgrid=False, linecolor=PALETTE["border"], tickfont=dict(color=PALETTE["slate"])),
            yaxis=dict(gridcolor="#EEF3F6", linecolor=PALETTE["border"], tickfont=dict(color=PALETTE["slate"])),
            legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1, font=dict(size=11)),
            hoverlabel=dict(bgcolor=PALETTE["navy"], font_size=12, font_color="#FFFFFF", bordercolor=PALETTE["navy"]),
        )
    )
    pio.templates["riverguard"] = template
    pio.templates.default = "riverguard"
