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

st.title("Problem 3: Gender Differences in Depression")
st.markdown(
    """
    <div class="callout-box">
        Depression severity may differ between male and female undergraduate students.
        The gender profile from the supporting dataset provides demographic context.
    </div>
    """,
    unsafe_allow_html=True,
)

with st.sidebar:
    st.header("Filters — Problem 3")
    supp_chart_type = st.radio("Supporting Gender Chart", ["Bar", "Donut"])

ct = pd.crosstab(df_main["gender"], df_main["bdi_level"]).reindex(columns=BDI_ORDER, fill_value=0)
chi2, p, v = chi2_summary(ct)

m1, m2, m3 = st.columns(3)
m1.metric("Main Gender Split (M / F)", f"{(df_main['gender']=='Male').sum()} / {(df_main['gender']=='Female').sum()}")
m2.metric("Supporting Gender Split (M / F)", f"{(df_supp['Gender']=='Male').sum():,} / {(df_supp['Gender']=='Female').sum():,}")
m3.metric("Chi-Square (Gender × BDI)", f"{chi2:.2f} (p={p:.3f})")

c1, c2 = st.columns(2)

with c1:
    st.subheader("Depression Severity by Gender — 100% Stacked (Main)")
    pct = (ct.div(ct.sum(axis=1).replace(0, 1), axis=0) * 100).reset_index()
    melted = pct.melt(id_vars="gender", var_name="bdi_level", value_name="Percentage")
    fig1 = px.bar(
        melted,
        x="gender",
        y="Percentage",
        color="bdi_level",
        barmode="stack",
        text=melted["Percentage"].round(1).astype(str) + "%",
        category_orders={"bdi_level": BDI_ORDER},
        color_discrete_map=BDI_COLORS,
        labels={"gender": "Gender", "Percentage": "Percentage (%)", "bdi_level": "BDI Level"},
    )
    fig1.update_layout(yaxis_range=[0, 100])
    st.plotly_chart(style_fig(fig1), use_container_width=True)

with c2:
    st.subheader("Gender Distribution (Supporting Context)")
    g_df = df_supp["Gender"].value_counts().reset_index()
    g_df.columns = ["Gender", "Count"]
    if supp_chart_type == "Donut":
        fig2 = px.pie(
            g_df,
            names="Gender",
            values="Count",
            hole=0.45,
            color="Gender",
            color_discrete_map={"Male": NAVY, "Female": TEAL},
        )
    else:
        fig2 = px.bar(
            g_df,
            x="Gender",
            y="Count",
            text_auto=True,
            color="Gender",
            color_discrete_map={"Male": NAVY, "Female": TEAL},
        )
        fig2.update_layout(showlegend=False)
    st.plotly_chart(style_fig(fig2), use_container_width=True)

sig_text = "statistically significant" if p < 0.05 else "not statistically significant at α = 0.05"
st.markdown(
    f"""
    <div class="takeaway-box">
        <strong>Key Takeaway:</strong> Gender differences in BDI severity are <strong>{sig_text}</strong>
        (χ² = {chi2:.2f}, p = {p:.4f}). Both datasets skew slightly male (Main: 71.4% Male; Supporting: 57.7% Male).
    </div>
    """,
    unsafe_allow_html=True,
)
