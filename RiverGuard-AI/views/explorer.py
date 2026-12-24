import streamlit as st
from components.ui import render_section_header


def render(df, schema):
    render_section_header("Dataset Explorer", "Search, filter, inspect, and export raw monitoring observations.")
    if df.empty:
        st.info("No records available.")
        return

    filtered = df.copy()
    c1, c2, c3 = st.columns([1.4, 1, 1])
    with c1:
        query = st.text_input("Search across text columns", placeholder="e.g., Bhopal, Station ID...")
    with c2:
        dist_col = schema.get("district")
        if dist_col:
            selected_dist = st.multiselect("District", sorted(df[dist_col].dropna().astype(str).unique()))
            if selected_dist:
                filtered = filtered[filtered[dist_col].astype(str).isin(selected_dist)]
    with c3:
        st_col = schema.get("station")
        if st_col:
            selected_st = st.multiselect("Station", sorted(filtered[st_col].dropna().astype(str).unique()))
            if selected_st:
                filtered = filtered[filtered[st_col].astype(str).isin(selected_st)]

    if query:
        mask = filtered.astype(str).apply(lambda col: col.str.contains(query, case=False, na=False)).any(axis=1)
        filtered = filtered[mask]

    st.caption(f"Showing {len(filtered):,} of {len(df):,} records")
    st.dataframe(filtered.head(500), use_container_width=True, hide_index=True)

    st.download_button(
        "Download Filtered CSV",
        data=filtered.to_csv(index=False).encode("utf-8"),
        file_name="riverguard_filtered_dataset.csv",
        mime="text/csv",
    )
