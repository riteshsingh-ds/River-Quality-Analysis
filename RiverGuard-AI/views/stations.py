import plotly.express as px
import streamlit as st
from components.ui import render_section_header
from components.theme import PALETTE


def render(df, schema):
    render_section_header(
        "Monitoring Stations",
        "Geospatial overview using verified coordinates from the active dataset. River names are not inferred.",
    )
    lat_col, lon_col = schema.get("lat"), schema.get("lon")
    station_col, dist_col = schema.get("station"), schema.get("district")

    if not lat_col or not lon_col:
        st.info("Latitude and longitude columns were not detected in the active dataset.")
        return

    map_df = df.dropna(subset=[lat_col, lon_col]).copy()
    if dist_col:
        dists = ["All"] + sorted(map_df[dist_col].dropna().astype(str).unique().tolist())
        chosen = st.selectbox("Filter by District", dists)
        if chosen != "All":
            map_df = map_df[map_df[dist_col].astype(str) == chosen]

    fig = px.scatter_mapbox(
        map_df,
        lat=lat_col,
        lon=lon_col,
        hover_name=station_col if station_col else None,
        color=dist_col if dist_col else None,
        zoom=5.8,
        height=520,
        title="Verified Monitoring Station Locations — Madhya Pradesh",
        color_discrete_sequence=[PALETTE["teal"], PALETTE["ocean"], PALETTE["cyan"], "#475569"],
    )
    fig.update_layout(mapbox_style="carto-positron", margin=dict(l=0, r=0, t=44, b=0))
    st.plotly_chart(fig, use_container_width=True)
    st.dataframe(map_df.head(100), use_container_width=True, hide_index=True)
