"""Page 3: Gender Differences in Depression."""

import pandas as pd
import plotly.express as px
import streamlit as st

from utils.data_loader import load_mental_health_data, load_performance_data
from utils.stats_helpers import chi_square_summary, format_p_value
from utils.ui_theme import (
    BDI_COLORS,
    BDI_ORDER,
    PALETTE,
    apply_theme,
    render_data_lineage_notice,
    render_kpi_row,
    render_section_header,
)

st.set_page_config(page_title="Page 3 | Gender Differences", page_icon="⚖️", layout="wide")
apply_theme()

df_sci = load_mental_health_data()
df_perf = load_performance_data()

st.title("Page 3: Gender Differences in Depression")
st.markdown(
    "**Research Objective:** Compare depression severity (`bdi_level`) across `gender` in the primary "
    "cohort, while presenting `Gender` from `student performance.csv` separately as context."
)
st.write(
    "Because raw counts can be skewed by uneven sample sizes (71.4% Male vs. 28.6% Female in the "
    "primary dataset), 100% stacked proportions are essential for fair comparison."
)

years_all = sorted(df_sci["academic_year"].dropna().unique().tolist())
genders_all = sorted(df_sci["gender"].dropna().unique().tolist())

if st.sidebar.button("Reset Filters (Page 3)", key="reset_p3"):
    for k in ["p3_years", "p3_gender", "p3_bdi"]:
        st.session_state.pop(k, None)
    st.rerun()

sel_years = st.sidebar.multiselect("Academic Year", years_all, default=years_all, key="p3_years")
sel_gender = st.sidebar.multiselect("Gender (SCI)", genders_all, default=genders_all, key="p3_gender")
sel_bdi = st.sidebar.multiselect("Depression Level (bdi_level)", BDI_ORDER, default=BDI_ORDER, key="p3_bdi")

filtered = df_sci[
    df_sci["academic_year"].isin(sel_years)
    & df_sci["gender"].isin(sel_gender)
    & df_sci["bdi_level"].isin(sel_bdi)
].copy()

render_data_lineage_notice()

chi = chi_square_summary(filtered, "gender", "bdi_level")
fem_sev = (
    (filtered[filtered["gender"] == "Female"]["bdi_level"] == "Severe").mean() * 100
    if (filtered["gender"] == "Female").any()
    else 0.0
)
male_sev = (
    (filtered[filtered["gender"] == "Male"]["bdi_level"] == "Severe").mean() * 100
    if (filtered["gender"] == "Male").any()
    else 0.0
)

render_kpi_row(
    [
        ("Filtered Records (n)", f"{len(filtered)}", f"of {len(df_sci)} primary records"),
        ("Female Severe BDI", f"{fem_sev:.1f}%", "Within female subgroup"),
        ("Male Severe BDI", f"{male_sev:.1f}%", "Within male subgroup"),
        ("Chi-Square p-value", format_p_value(chi["p_value"]) if chi["valid"] else "N/A", f"V = {chi['cramers_v']:.3f}" if chi["valid"] else ""),
    ]
)

if filtered.empty:
    st.warning("No records match the current filter selection.")
    st.stop()

render_section_header(5, "Main Visualisations")
c1, c2 = st.columns(2)

ct_counts = pd.crosstab(filtered["gender"], filtered["bdi_level"]).reindex(columns=BDI_ORDER, fill_value=0)
ct_prop = ct_counts.div(ct_counts.sum(axis=1).replace(0, 1), axis=0) * 100
prop_long = ct_prop.reset_index().melt(id_vars="gender", var_name="bdi_level", value_name="pct")
cnt_long = ct_counts.reset_index().melt(id_vars="gender", var_name="bdi_level", value_name="count")

with c1:
    fig_100 = px.bar(
        prop_long,
        x="gender",
        y="pct",
        color="bdi_level",
        color_discrete_map=BDI_COLORS,
        barmode="stack",
        title="100% Stacked Bar: BDI Severity by Gender",
        labels={"gender": "Gender", "pct": "Percentage (%)", "bdi_level": "BDI Level"},
    )
    fig_100.update_layout(plot_bgcolor="white", yaxis=dict(range=[0, 100]))
    st.plotly_chart(fig_100, use_container_width=True)
    st.markdown(
        '<div class="caption-note"><strong>Interpretation:</strong> Normalises for sample imbalance so '
        "relative severity shares can be compared directly between genders.</div>",
        unsafe_allow_html=True,
    )

with c2:
    fig_grp = px.bar(
        cnt_long,
        x="bdi_level",
        y="count",
        color="gender",
        barmode="group",
        title="Grouped Bar: Depression Counts by Gender",
        labels={"bdi_level": "BDI Level", "count": "Students", "gender": "Gender"},
        color_discrete_sequence=[PALETTE["primary_blue"], PALETTE["light_purple"]],
    )
    fig_grp.update_layout(plot_bgcolor="white")
    st.plotly_chart(fig_grp, use_container_width=True)
    st.markdown(
        '<div class="caption-note"><strong>Interpretation:</strong> Shows raw counts, reflecting the '
        "larger male representation in the primary dataset.</div>",
        unsafe_allow_html=True,
    )

render_section_header(6, "Supporting Visualisations (Independent Gender Context)")
perf_gen = df_perf["Gender"].value_counts().reset_index()
perf_gen.columns = ["Gender", "count"]
fig_pgen = px.pie(
    perf_gen,
    names="Gender",
    values="count",
    title="Gender Distribution in student performance.csv (Context Only)",
    color_discrete_sequence=[PALETTE["subtle_teal"], PALETTE["primary_blue"]],
)
st.plotly_chart(fig_pgen, use_container_width=True)

render_section_header(7, "Statistical Findings")
st.dataframe(ct_counts.reset_index(), use_container_width=True, hide_index=True)
if chi["valid"]:
    st.write(
        f"Pearson χ² = {chi['chi2']:.3f}, df = {chi['dof']}, p = {format_p_value(chi['p_value'])}, "
        f"Cramér's V = {chi['cramers_v']:.3f}."
    )

render_section_header(8, "Interpretation & Insights")
st.write(
    "A statistically significant association exists between gender and BDI severity (p = 0.027 in the "
    "full cohort), with modest effect size."
)

render_section_header(9, "Conclusion")
st.write(
    "Gender-sensitive outreach is supported, while keeping sample-balance caveats explicit in academic reporting."
)

csv_bytes = filtered[["gender", "academic_year", "bdi_level"]].to_csv(index=False).encode("utf-8")
st.download_button("Download Filtered Gender Data (CSV)", data=csv_bytes, file_name="page3_gender_filtered.csv", mime="text/csv")
