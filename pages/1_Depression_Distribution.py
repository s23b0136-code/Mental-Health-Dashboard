import pandas as pd
import plotly.express as px
import streamlit as st
from utils import (
    BDI_COLORS,
    BDI_ORDER,
    NAVY,
    TEAL,
    apply_theme,
    chi2_summary,
    load_datasets,
    style_fig,
)

apply_theme(st.session_state.get("presentation_mode", False))
df_main, df_supp = load_datasets()

st.title("Problem 1: Depression Among Undergraduate Students")
st.markdown(
    """
    <div class="callout-box">
        Undergraduate students may experience depression of varying severity, and this may differ
        between academic years. Examination scores from the supporting dataset provide academic context.
    </div>
    """,
    unsafe_allow_html=True,
)

with st.sidebar:
    st.header("Filters — Problem 1")
    years = sorted(df_main["academic_year"].unique())
    selected_years = st.multiselect("Academic Year (Main)", years, default=years)
    norm_mode = st.radio("Main Bar Mode", ["Counts (Stacked)", "100% Share"])
    supp_gender = st.selectbox(
        "Supporting Exam_Score Filter (Gender)",
        ["All"] + sorted(df_supp["Gender"].unique().tolist()),
    )

df_m = df_main[df_main["academic_year"].isin(selected_years)] if selected_years else df_main.iloc[0:0]
df_s = df_supp if supp_gender == "All" else df_supp[df_supp["Gender"] == supp_gender]

ct = pd.crosstab(df_m["academic_year"], df_m["bdi_level"]).reindex(columns=BDI_ORDER, fill_value=0)
chi2, p, v = chi2_summary(ct)

m1, m2, m3 = st.columns(3)
m1.metric("Filtered Main Students", f"{len(df_m):,}")
m2.metric("Chi-Square (Year × BDI)", f"{chi2:.2f} (p={p:.3f})" if chi2 is not None else "N/A")
m3.metric("Supporting Mean Exam Score", f"{df_s['Exam_Score'].mean():.2f}")

c1, c2 = st.columns(2)

with c1:
    st.subheader("Depression Severity by Academic Year (Main)")
    if norm_mode == "100% Share" and len(df_m) > 0:
        plot_df = (ct.div(ct.sum(axis=1).replace(0, 1), axis=0) * 100).reset_index()
        plot_df = plot_df.melt(id_vars="academic_year", var_name="bdi_level", value_name="Value")
        y_label = "Percentage (%)"
    else:
        plot_df = ct.reset_index().melt(id_vars="academic_year", var_name="bdi_level", value_name="Value")
        y_label = "Students"
    plot_df["academic_year"] = plot_df["academic_year"].astype(str)

    fig1 = px.bar(
        plot_df,
        x="academic_year",
        y="Value",
        color="bdi_level",
        barmode="stack",
        category_orders={"bdi_level": BDI_ORDER},
        color_discrete_map=BDI_COLORS,
        labels={"academic_year": "Academic Year", "Value": y_label, "bdi_level": "BDI Level"},
    )
    st.plotly_chart(style_fig(fig1), use_container_width=True)

with c2:
    st.subheader("Exam Score Distribution (Supporting Context)")
    fig2 = px.histogram(
        df_s,
        x="Exam_Score",
        nbins=25,
        color_discrete_sequence=[NAVY],
        labels={"Exam_Score": "Exam Score"},
    )
    mean_score = df_s["Exam_Score"].mean()
    fig2.add_vline(x=mean_score, line_dash="dash", line_color=TEAL, annotation_text=f"Mean: {mean_score:.1f}")
    st.plotly_chart(style_fig(fig2), use_container_width=True)

if chi2 is not None:
    sig_text = "statistically significant" if p < 0.05 else "not statistically significant at α = 0.05"
    st.markdown(
        f"""
        <div class="takeaway-box">
            <strong>Key Takeaway:</strong> The association between academic year and BDI severity is
            <strong>{sig_text}</strong> (χ² = {chi2:.2f}, p = {p:.4f}, Cramér's V = {v:.2f}).
            Supporting exam scores center around <strong>{df_s['Exam_Score'].mean():.2f}</strong>
            (SD = {df_s['Exam_Score'].std():.2f}).
        </div>
        """,
        unsafe_allow_html=True,
    )
