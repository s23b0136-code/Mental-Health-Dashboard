"""Page 1: Depression Among Undergraduate Students."""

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

st.set_page_config(page_title="Page 1 | Depression Overview", page_icon="📉", layout="wide")
apply_theme()

df_sci = load_mental_health_data()
df_perf = load_performance_data()

# 1. Title & Research Objective
st.title("Page 1: Depression Among Undergraduate Students")
st.markdown(
    "**Research Objective:** Analyse the prevalence, frequency, percentage, and academic-year "
    "distribution of BDI depression severity (`bdi_level`, `academic_year`), with `Exam_Score` "
    "presented separately as supporting academic context."
)

# 2. Short Introduction
st.write(
    "Depression severity measured by Beck Depression Inventory categories can vary across stages of "
    "university study. Below, primary cohort filters control the BDI and academic-year analyses, "
    "while the supporting performance dataset remains unmerged for methodological integrity."
)

# 4. Interactive Filters (sidebar)
years_all = sorted(df_sci["academic_year"].dropna().unique().tolist())
genders_all = sorted(df_sci["gender"].dropna().unique().tolist())

if st.sidebar.button("Reset Filters (Page 1)", key="reset_p1"):
    for k in ["p1_years", "p1_bdi", "p1_gender"]:
        st.session_state.pop(k, None)
    st.rerun()

sel_years = st.sidebar.multiselect("Academic Year", years_all, default=years_all, key="p1_years")
sel_bdi = st.sidebar.multiselect("Depression Level (bdi_level)", BDI_ORDER, default=BDI_ORDER, key="p1_bdi")
sel_gender = st.sidebar.multiselect("Gender (SCI)", genders_all, default=genders_all, key="p1_gender")

filtered = df_sci[
    df_sci["academic_year"].isin(sel_years)
    & df_sci["bdi_level"].isin(sel_bdi)
    & df_sci["gender"].isin(sel_gender)
].copy()

render_data_lineage_notice()

# 3. KPIs
n_filt = len(filtered)
severe_count = int((filtered["bdi_level"] == "Severe").sum())
severe_pct = (severe_count / n_filt * 100) if n_filt else 0.0
modal_level = filtered["bdi_level"].mode().iloc[0] if n_filt else "N/A"

render_kpi_row(
    [
        ("Filtered Records (n)", f"{n_filt}", f"of {len(df_sci)} primary records"),
        ("Severe BDI Share", f"{severe_pct:.1f}%", f"{severe_count} students"),
        ("Modal BDI Category", str(modal_level), "Most frequent in selection"),
        ("Exam Score Mean (Context)", f"{df_perf['Exam_Score'].mean():.2f}", f"SD = {df_perf['Exam_Score'].std():.2f} (n={len(df_perf)})"),
    ]
)

if n_filt == 0:
    st.warning("No records match the current filter selection. Click 'Reset Filters (Page 1)'.")
    st.stop()

# 5. Main Visualisations
render_section_header(5, "Main Visualisations (Primary Mental Health Cohort)")
c1, c2 = st.columns(2)

dist_df = (
    filtered["bdi_level"]
    .value_counts()
    .reindex(BDI_ORDER, fill_value=0)
    .reset_index()
)
dist_df.columns = ["bdi_level", "count"]
dist_df["pct"] = (dist_df["count"] / n_filt * 100).round(1)

with c1:
    fig_bar = px.bar(
        dist_df,
        x="bdi_level",
        y="count",
        color="bdi_level",
        color_discrete_map=BDI_COLORS,
        text=dist_df.apply(lambda r: f"{int(r['count'])} ({r['pct']}%)", axis=1),
        title="BDI Depression Severity Distribution",
        labels={"bdi_level": "Depression Severity", "count": "Number of Students"},
    )
    fig_bar.update_layout(showlegend=False, plot_bgcolor="white")
    st.plotly_chart(fig_bar, use_container_width=True)
    st.markdown(
        '<div class="caption-note"><strong>Interpretation:</strong> Displays exact student counts and '
        "shares across BDI severity tiers for the active filter selection.</div>",
        unsafe_allow_html=True,
    )

yr_ct = pd.crosstab(filtered["academic_year"], filtered["bdi_level"]).reindex(columns=BDI_ORDER, fill_value=0)
yr_long = yr_ct.reset_index().melt(id_vars="academic_year", var_name="bdi_level", value_name="count")

with c2:
    fig_stack = px.bar(
        yr_long,
        x="academic_year",
        y="count",
        color="bdi_level",
        color_discrete_map=BDI_COLORS,
        barmode="stack",
        title="Depression Severity Stacked by Academic Year",
        labels={"academic_year": "Academic Year", "count": "Number of Students", "bdi_level": "BDI Level"},
    )
    fig_stack.update_layout(plot_bgcolor="white", xaxis=dict(type="category"))
    st.plotly_chart(fig_stack, use_container_width=True)
    st.markdown(
        '<div class="caption-note"><strong>Interpretation:</strong> Compares volume and severity mix '
        "across Years 1–4 without assuming longitudinal tracking.</div>",
        unsafe_allow_html=True,
    )

# 6. Supporting Visualisations
render_section_header(6, "Supporting Visualisations (Independent Performance Context)")
s1, s2 = st.columns(2)
with s1:
    fig_hist = px.histogram(
        df_perf,
        x="Exam_Score",
        nbins=20,
        title="Exam Score Distribution (Supporting Dataset)",
        labels={"Exam_Score": "Exam Score"},
        color_discrete_sequence=[PALETTE["primary_blue"]],
    )
    fig_hist.update_layout(plot_bgcolor="white")
    st.plotly_chart(fig_hist, use_container_width=True)
with s2:
    fig_box = px.box(
        df_perf,
        x="Gender",
        y="Exam_Score",
        color="Gender",
        title="Exam Score Spread by Gender (Supporting Dataset)",
        color_discrete_sequence=[PALETTE["subtle_teal"], PALETTE["light_purple"]],
    )
    fig_box.update_layout(showlegend=False, plot_bgcolor="white")
    st.plotly_chart(fig_box, use_container_width=True)

st.markdown(
    '<div class="caption-note"><strong>Context Note:</strong> Because <code>Exam_Score</code> belongs to '
    "an unlinked dataset, it cannot be plotted directly against <code>bdi_level</code> as paired student outcomes.</div>",
    unsafe_allow_html=True,
)

# 7. Statistical Findings
render_section_header(7, "Statistical Findings")
st.dataframe(dist_df, use_container_width=True, hide_index=True)

chi = chi_square_summary(filtered, "academic_year", "bdi_level")
if chi["valid"]:
    st.write(
        f"**Chi-Square Test (`academic_year` × `bdi_level`):** χ² = {chi['chi2']:.3f}, "
        f"df = {chi['dof']}, p = {format_p_value(chi['p_value'])}, Cramér's V = {chi['cramers_v']:.3f}."
    )

# 8. Interpretation & Insights + 9. Conclusion
render_section_header(8, "Interpretation & Insights")
st.write(
    "In the unfiltered cohort, Minimal (33.0%) and Severe (28.4%) represent the two largest BDI groups. "
    "Differences across academic years are not statistically significant at α = 0.05 (p = 0.166)."
)

render_section_header(9, "Conclusion")
st.write(
    "Depression severity is a substantial presence across undergraduate years rather than confined to a "
    "single cohort year; institutions should pair screening with cross-year support services."
)

# CSV Download
csv_bytes = filtered[["gender", "academic_year", "bdi_level", "bdi_level_code"]].to_csv(index=False).encode("utf-8")
st.download_button(
    "Download Filtered Primary Data (CSV)",
    data=csv_bytes,
    file_name="page1_depression_filtered.csv",
    mime="text/csv",
)
