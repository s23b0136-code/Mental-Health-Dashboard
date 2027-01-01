"""Page 4: Depression and Sleep Patterns."""

import pandas as pd
import plotly.express as px
import streamlit as st

from utils.data_loader import load_mental_health_data, load_performance_data
from utils.stats_helpers import chi_square_summary, format_p_value, spearman_summary
from utils.ui_theme import (
    BDI_ORDER,
    PALETTE,
    apply_theme,
    render_data_lineage_notice,
    render_kpi_row,
    render_section_header,
)

st.set_page_config(page_title="Page 4 | Depression & Sleep", page_icon="🌙", layout="wide")
apply_theme()

df_sci = load_mental_health_data()
df_perf = load_performance_data()

st.title("Page 4: Depression and Sleep Patterns")
st.markdown("**Research Objective:** Investigate `sleep_duration` across `bdi_level`, with `Sleep_Hours` presented separately as lifestyle context.")
st.write("Combines contingency heatmaps and box plots for the primary ordinal sleep index with discrete hour counts from the supporting dataset.")

render_data_lineage_notice()
if df_sci.empty or df_perf.empty:
    st.error("Required datasets are missing. Check `data/` or the repository root.")
    st.stop()

years_all = sorted(df_sci["academic_year"].dropna().unique().tolist())
genders_all = sorted(df_sci["gender"].dropna().unique().tolist())

if st.sidebar.button("Reset Filters", key="reset_p4"):
    for k in ["p4_years", "p4_gender", "p4_bdi"]:
        st.session_state.pop(k, None)
    st.rerun()

sel_years = st.sidebar.multiselect("Academic Year", years_all, default=years_all, key="p4_years")
sel_gender = st.sidebar.multiselect("Gender (SCI)", genders_all, default=genders_all, key="p4_gender")
sel_bdi = st.sidebar.multiselect("Depression Level (bdi_level)", BDI_ORDER, default=BDI_ORDER, key="p4_bdi")

filtered = df_sci[
    df_sci["academic_year"].isin(sel_years)
    & df_sci["gender"].isin(sel_gender)
    & df_sci["bdi_level"].isin(sel_bdi)
].copy()

rho = spearman_summary(filtered, "bdi_level_code", "sleep_duration")
chi = chi_square_summary(filtered, "bdi_level", "sleep_duration")

render_kpi_row(
    [
        ("Filtered Cohort (N)", f"{len(filtered)}", f"of {len(df_sci)} primary records"),
        ("Mean Sleep Code", f"{filtered['sleep_duration'].mean():.2f}" if len(filtered) else "N/A", "Scale 0–5"),
        ("Spearman ρ", f"{rho['rho']:.3f}" if rho["valid"] else "N/A", f"p={format_p_value(rho['p_value'])}" if rho["valid"] else ""),
        ("Mean Sleep Hours", f"{df_perf['Sleep_Hours'].mean():.2f} hrs", f"SD={df_perf['Sleep_Hours'].std():.2f} (context)"),
    ]
)

if filtered.empty:
    st.warning("No records match the current filter selection.")
    st.stop()

render_section_header(5, "Main Visualisations")
c1, c2 = st.columns(2)

hm = pd.crosstab(filtered["bdi_level"], filtered["sleep_duration"]).reindex(index=BDI_ORDER, fill_value=0)
with c1:
    fig_hm = px.imshow(
        hm,
        text_auto=True,
        aspect="auto",
        color_continuous_scale=[[0, "#F8FAFC"], [0.5, PALETTE["subtle_teal"]], [1, PALETTE["deep_blue"]]],
        title="Heatmap: BDI Level vs. Sleep Duration Index",
        labels={"x": "sleep_duration", "y": "bdi_level", "color": "Count"},
    )
    st.plotly_chart(fig_hm, use_container_width=True)
    st.markdown('<div class="caption-note"><strong>Evidence:</strong> Code 2 is most common overall (161, 32.2%); χ² = 35.691, p = 0.002.</div>', unsafe_allow_html=True)

with c2:
    fig_box = px.box(
        filtered,
        x="bdi_level",
        y="sleep_duration",
        color="bdi_level",
        category_orders={"bdi_level": BDI_ORDER},
        title="Sleep Duration Distribution by Depression Category",
        labels={"bdi_level": "BDI Level", "sleep_duration": "sleep_duration"},
        color_discrete_sequence=[PALETTE["subtle_teal"], PALETTE["primary_blue"], PALETTE["light_purple"], PALETTE["deep_blue"]],
    )
    fig_box.update_layout(showlegend=False, plot_bgcolor="white")
    st.plotly_chart(fig_box, use_container_width=True)
    st.markdown('<div class="caption-note"><strong>Evidence:</strong> Weak negative rank correlation (ρ = −0.123, p = 0.006).</div>', unsafe_allow_html=True)

render_section_header(6, "Supporting Visualisations (Independent Context)")
sh_df = df_perf["Sleep_Hours"].value_counts().sort_index().reset_index()
sh_df.columns = ["Sleep_Hours", "count"]
fig_sh = px.bar(sh_df, x="Sleep_Hours", y="count", title="Reported Sleep Hours Distribution", labels={"Sleep_Hours": "Sleep Hours", "count": "Students"}, color_discrete_sequence=[PALETTE["light_purple"]])
fig_sh.update_layout(plot_bgcolor="white")
st.plotly_chart(fig_sh, use_container_width=True)

render_section_header(7, "Statistical Findings")
if rho["valid"] and chi["valid"]:
    st.write(f"Spearman ρ = {rho['rho']:.3f} (p = {format_p_value(rho['p_value'])}); χ² = {chi['chi2']:.3f}, df = {chi['dof']}, p = {format_p_value(chi['p_value'])}.")

render_section_header(8, "Interpretation & Insights")
st.write("Sleep duration has a modest inverse association with depression severity and should be interpreted alongside psychosocial factors.")

render_section_header(9, "Conclusion")
st.write("Sleep-hygiene education is helpful as a supporting measure rather than a standalone intervention.")

st.download_button(
    "Download Filtered Sleep CSV",
    data=filtered[["gender", "academic_year", "bdi_level", "sleep_duration"]].to_csv(index=False).encode("utf-8"),
    file_name="page4_sleep_filtered.csv",
    mime="text/csv",
)
