import plotly.express as px
import streamlit as st
from components.ui import render_section_header
from components.theme import PALETTE


def render(df, schema):
    render_section_header("Water Analytics", "Statistical distributions, comparisons, and correlations.")
    if df.empty:
        st.info("No dataset loaded.")
        return

    num_cols = df.select_dtypes(include="number").columns.tolist()
    if not num_cols:
        st.info("No numeric parameters found.")
        return

    chosen = st.selectbox("Select Parameter", num_cols)
    c1, c2 = st.columns(2)
    with c1:
        fig = px.histogram(df.dropna(subset=[chosen]), x=chosen, nbins=30, title=f"Distribution of {chosen}", color_discrete_sequence=[PALETTE["teal"]])
        st.plotly_chart(fig, use_container_width=True)
    with c2:
        dist_col = schema.get("district")
        if dist_col:
            fig2 = px.box(df.dropna(subset=[chosen]), x=dist_col, y=chosen, title=f"{chosen} by District", color_discrete_sequence=[PALETTE["ocean"]])
            st.plotly_chart(fig2, use_container_width=True)
        else:
            st.info("No district column detected for comparison.")

    if len(num_cols) >= 2:
        corr = df[num_cols].corr(numeric_only=True)
        fig_corr = px.imshow(corr, text_auto=".2f", color_continuous_scale="Teal", title="Numeric Parameter Correlation Matrix")
        st.plotly_chart(fig_corr, use_container_width=True)
