"""Page 2: Relationship Between Depression and Loneliness."""

import pandas as pd
import plotly.express as px
import streamlit as st

from utils.data_loader import load_mental_health_data, load_performance_data
from utils.stats_helpers import chi_square_summary, format_p_value, spearman_summary
from utils.ui_theme import (
    BDI_COLORS,
    BDI_ORDER,
    PALETTE,
    UCLA_ORDER,
    apply_theme,
    render_data_lineage_notice,
    render_kpi_row,
    render_section_header,
)

st.set_page_config(page_title="Page 2 | Depression & Loneliness", page_icon="🤝", layout="wide")
apply_theme()

df_sci = load_mental_health_data()
df_perf = load_performance_data()

st.title("Page 2: Relationship Between Depression and Loneliness")
st.markdown(
    "**Research Objective:** Examine the association between depression severity (`bdi_level`) and "
    "loneliness (`ucla_level`), with `Peer_Influence` examined separately as social context."
)
st.write(
    "Loneliness and depressive symptoms frequently co-occur in university populations. Use the sidebar "
    "filters to explore how severity and loneliness cross-tabulate across subgroups."
)

years_all = sorted(df_sci["academic_year"].dropna().unique().tolist())
ucla_present = [u for u in UCLA_ORDER if u in df_sci["ucla_level"].dropna().unique()]

if st.sidebar.button("Reset Filters (Page 2)", key="reset_p2"):
    for k in ["p2_years", "p2_bdi", "p2_ucla"]:
        st.session_state.pop(k, None)
    st.rerun()

sel_years = st.sidebar.multiselect("Academic Year", years_all, default=years_all, key="p2_years")
sel_bdi = st.sidebar.multiselect("Depression Level (bdi_level)", BDI_ORDER, default=BDI_ORDER, key="p2_bdi")
sel_ucla = st.sidebar.multiselect("Loneliness Level (ucla_level)", ucla_present, default=ucla_present, key="p2_ucla")

filtered = df_sci[
    df_sci["academic_year"].isin(sel_years)
    & df_sci["bdi_level"].isin(sel_bdi)
    & df_sci["ucla_level"].isin(sel_ucla)
].copy()

render_data_lineage_notice()

rho_res = spearman_summary(filtered, "bdi_level_code", "ucla_level_code")
chi_res = chi_square_summary(filtered, "bdi_level", "ucla_level")

render_kpi_row(
    [
        ("Filtered Records (n)", f"{len(filtered)}", f"of {len(df_sci)} primary records"),
        ("Spearman ρ", f"{rho_res['rho']:.3f}" if rho_res["valid"] else "N/A", f"p = {format_p_value(rho_res['p_value'])}" if rho_res["valid"] else ""),
        ("Chi-Square χ²", f"{chi_res['chi2']:.1f}" if chi_res["valid"] else "N/A", f"V = {chi_res['cramers_v']:.3f}" if chi_res["valid"] else ""),
        ("Peer Influence Modes", f"{df_perf['Peer_Influence'].nunique()}", "Supporting dataset (n=500)"),
    ]
)

if filtered.empty:
    st.warning("No records match the current filter selection.")
    st.stop()

render_section_header(5, "Main Visualisations")
c1, c2 = st.columns(2)

ct_pct = pd.crosstab(filtered["bdi_level"], filtered["ucla_level"], normalize="index") * 100
ct_pct = ct_pct.reindex(index=BDI_ORDER, columns=ucla_present, fill_value=0.0)

with c1:
    fig_heat = px.imshow(
        ct_pct,
        text_auto=".1f",
        aspect="auto",
        color_continuous_scale=[[0, "#EFF6FF"], [0.5, PALETTE["light_purple"]], [1, PALETTE["deep_blue"]]],
        title="Row-Normalized Heatmap: BDI Level vs. UCLA Loneliness (%)",
        labels={"x": "UCLA Loneliness Level", "y": "BDI Level", "color": "Row %"},
    )
    st.plotly_chart(fig_heat, use_container_width=True)
    st.markdown(
        '<div class="caption-note"><strong>Interpretation:</strong> Higher BDI categories concentrate '
        "progressively toward Moderately High and High UCLA loneliness tiers.</div>",
        unsafe_allow_html=True,
    )

comp_df = (
    filtered.groupby(["ucla_level", "bdi_level"], observed=False)
    .size()
    .reset_index(name="count")
)
with c2:
    fig_comp = px.bar(
        comp_df,
        x="ucla_level",
        y="count",
        color="bdi_level",
        color_discrete_map=BDI_COLORS,
        barmode="group",
        title="Depression Counts Grouped by Loneliness Level",
        labels={"ucla_level": "UCLA Loneliness Level", "count": "Students"},
    )
    fig_comp.update_layout(plot_bgcolor="white")
    st.plotly_chart(fig_comp, use_container_width=True)
    st.markdown(
        '<div class="caption-note"><strong>Interpretation:</strong> Grouped counts highlight both the '
        "volume of Moderate/Moderately High cases and the rarity of High UCLA scores.</div>",
        unsafe_allow_html=True,
    )

render_section_header(6, "Supporting Visualisations (Peer Influence Context)")
peer_df = df_perf["Peer_Influence"].value_counts().reset_index()
peer_df.columns = ["Peer_Influence", "count"]
fig_peer = px.bar(
    peer_df,
    x="Peer_Influence",
    y="count",
    color="Peer_Influence",
    title="Peer Influence Distribution (Supporting Dataset)",
    color_discrete_sequence=[PALETTE["primary_blue"], PALETTE["subtle_teal"], PALETTE["light_purple"]],
)
fig_peer.update_layout(showlegend=False, plot_bgcolor="white")
st.plotly_chart(fig_peer, use_container_width=True)

render_section_header(7, "Statistical Findings")
if rho_res["valid"] and chi_res["valid"]:
    st.write(
        f"Spearman rank correlation confirms a strong positive monotonic relationship "
        f"(ρ = {rho_res['rho']:.3f}, p = {format_p_value(rho_res['p_value'])}), supported by "
        f"χ² = {chi_res['chi2']:.3f} (df = {chi_res['dof']}, Cramér's V = {chi_res['cramers_v']:.3f})."
    )

render_section_header(8, "Interpretation & Insights")
st.write(
    "Loneliness severity tracks closely with depression severity in the primary dataset, though "
    "cross-sectional data cannot establish causality."
)

render_section_header(9, "Conclusion")
st.write(
    "Peer-connection initiatives and social support screening should be integrated alongside clinical "
    "depression outreach."
)

csv_bytes = filtered[["gender", "academic_year", "bdi_level", "ucla_level", "ucla_level_code"]].to_csv(index=False).encode("utf-8")
st.download_button("Download Filtered Loneliness Data (CSV)", data=csv_bytes, file_name="page2_loneliness_filtered.csv", mime="text/csv")
