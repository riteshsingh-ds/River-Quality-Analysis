
"""Centralized design tokens and Plotly configuration."""

import plotly.graph_objects as go
import plotly.io as pio


# ============================================================
# BRAND IDENTITY
# ============================================================

BRAND = {
    "name": "RIVERGUARD AI",

    "full_title": (
        "Intelligent River Water Quality Forecasting "
        "& Contamination Early Warning System"
    ),

    "institution": (
        "Technocrats Institute of Technology, "
        "Bhopal, Madhya Pradesh"
    ),

    "department": (
        "Computer Science and Engineering — Data Science"
    ),

    "developer": "Ritesh Kumar Singh",

    "scope": "Madhya Pradesh, India",
}


# ============================================================
# DESIGN PALETTE
# ============================================================

PALETTE = {
    "navy": "#102A36",
    "ocean": "#164B59",
    "teal": "#087F8C",
    "cyan": "#45C7C0",

    "off_white": "#F3F7F8",
    "surface": "#FFFFFF",

    "slate": "#71838A",
    "text_dark": "#142B35",
    "border": "#E1E9EA",

    "warning": "#D99A32",
    "danger": "#DC5555",
    "success": "#059669",
}


# ============================================================
# PLOTLY THEME
# ============================================================

def register_plotly_template() -> None:

    template = go.layout.Template(

        layout=go.Layout(

            font=dict(
                family="DM Sans, Arial, sans-serif",
                color=PALETTE["text_dark"],
                size=12,
            ),

            paper_bgcolor=PALETTE["surface"],

            plot_bgcolor=PALETTE["surface"],

            colorway=[
                PALETTE["teal"],
                PALETTE["ocean"],
                PALETTE["cyan"],
                "#568E9B",
                "#64748B",
                PALETTE["warning"],
                PALETTE["danger"],
            ],

            margin=dict(
                l=45,
                r=25,
                t=55,
                b=45,
            ),

            title=dict(
                font=dict(
                    size=16,
                    color=PALETTE["navy"],
                ),
                x=0.02,
                xanchor="left",
            ),

            xaxis=dict(
                showgrid=False,
                linecolor=PALETTE["border"],
                tickfont=dict(
                    color=PALETTE["slate"],
                    size=11,
                ),
                zeroline=False,
            ),

            yaxis=dict(
                showgrid=True,
                gridcolor="#EEF3F6",
                linecolor=PALETTE["border"],
                tickfont=dict(
                    color=PALETTE["slate"],
                    size=11,
                ),
                zeroline=False,
            ),

            legend=dict(
                orientation="h",
                yanchor="bottom",
                y=1.02,
                xanchor="right",
                x=1,
                font=dict(size=11),
            ),

            hoverlabel=dict(
                bgcolor=PALETTE["navy"],
                font_size=12,
                font_color="#FFFFFF",
                bordercolor=PALETTE["navy"],
            ),

        )
    )

    pio.templates["riverguard"] = template

    pio.templates.default = "riverguard"
