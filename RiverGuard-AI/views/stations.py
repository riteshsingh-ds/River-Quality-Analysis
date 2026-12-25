
"""Monitoring Stations — RiverGuard AI."""

import pandas as pd
import plotly.express as px
import streamlit as st

from components.ui import render_section_header
from components.theme import PALETTE


def render(df, schema):

    render_section_header(
        "Monitoring Stations",
        "Geospatial overview using verified coordinates "
        "from the active dataset. River names are not inferred."
    )

    if df is None or df.empty:
        st.info("No monitoring records are available.")
        return

    # Detect coordinate columns
    lat_col = schema.get("lat")
    lon_col = schema.get("lon")
    station_col = schema.get("station")
    dist_col = schema.get("district")

    if not lat_col or not lon_col:
        st.warning(
            "Latitude or longitude columns were not detected. "
            "Check the dataset schema."
        )
        return

    # Prepare map data
    map_df = df.copy()

    map_df[lat_col] = pd.to_numeric(
        map_df[lat_col], errors="coerce"
    )

    map_df[lon_col] = pd.to_numeric(
        map_df[lon_col], errors="coerce"
    )

    map_df = map_df.dropna(
        subset=[lat_col, lon_col]
    )

    # Remove invalid geographical coordinates
    map_df = map_df[
        map_df[lat_col].between(-90, 90)
        & map_df[lon_col].between(-180, 180)
    ].copy()

    if map_df.empty:
        st.warning(
            "No valid geographical coordinates are available "
            "for mapping in the current dataset."
        )
        return

    # District filter
    if dist_col:
        districts = sorted(
            map_df[dist_col]
            .dropna()
            .astype(str)
            .unique()
            .tolist()
        )

        selected_district = st.selectbox(
            "Filter by District",
            options=["All"] + districts,
            key="stations_district_filter",
        )

        if selected_district != "All":
            map_df = map_df[
                map_df[dist_col].astype(str)
                == selected_district
            ]

    if map_df.empty:
        st.info("No stations found for the selected district.")
        return

    # Summary metrics
    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Mapped Records",
            f"{len(map_df):,}"
        )

    with col2:
        if station_col:
            station_count = map_df[station_col].nunique()
        else:
            station_count = len(map_df)

        st.metric(
            "Unique Stations",
            f"{station_count:,}"
        )

    with col3:
        if dist_col:
            district_count = map_df[dist_col].nunique()
        else:
            district_count = 0

        st.metric(
            "Districts",
            f"{district_count:,}"
        )

    st.markdown("### Geospatial Monitoring Map")

    # Build hover information
    hover_data = {}

    if dist_col:
        hover_data[dist_col] = True

    if station_col:
        hover_data[station_col] = True

    # Modern Plotly MapLibre API
    fig = px.scatter_map(
        map_df,
        lat=lat_col,
        lon=lon_col,
        hover_name=station_col if station_col else None,
        hover_data=hover_data,
        color=dist_col if dist_col else None,
        zoom=5.5,
        height=560,
        map_style="carto-positron",
        title="Verified Monitoring Locations — Madhya Pradesh",
        color_discrete_sequence=[
            PALETTE["teal"],
            PALETTE["ocean"],
            PALETTE["cyan"],
            "#475569",
        ],
    )

    fig.update_layout(
        margin=dict(l=0, r=0, t=55, b=0),
        legend_title_text="District",
    )

    st.plotly_chart(
        fig,
        use_container_width=True,
    )

    # Station records
    st.markdown("### Monitoring Records")

    display_df = map_df.head(500)

    st.dataframe(
        display_df,
        use_container_width=True,
        hide_index=True,
    )

    st.caption(
        "Map locations use coordinates present in the dataset. "
        "They do not establish river identity or confirm contamination."
    )
