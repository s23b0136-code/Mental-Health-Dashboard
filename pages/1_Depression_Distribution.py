import streamlit as st
import pandas as pd
import plotly.express as px
from utils import load_data, apply_custom_style, BDI_ORDER, BDI_COLORS, NAVY, TEAL

st.set_page_config(page_title="1. Depression Distribution", layout="wide")
apply_custom_style()

df_main, df_supp = load_data()

st.title("Problem 1: Depression Among Undergraduate Students")
st.info(
    "Undergraduate students may experience depression of varying severity, and this may differ "
    "between academic years. Examination scores from the separate student performance dataset "
    "provide academic context."
)

# Sidebar filter
years = sorted(df_main["academic_year"].unique())
selected_years = st.sidebar.multiselect("Filter Academic Year (Main)", years, default=years)
df_m = df_main[df_main["academic_year"].isin(selected_years)]

c1, c2 = st.columns(2)

with c1:
    st.subheader("Depression Severity by Academic Year (Main)")
    counts = (
        df_m.groupby(["academic_year", "bdi_level"], observed=False)
        .size()
        .reset_index(name="Count")
    )
    counts["academic_year"] = counts["academic_year"].astype(str)
    fig1 = px.bar(
        counts,
        x="academic_year",
        y="Count",
        color="bdi_level",
        barmode="stack",
        category_orders={"bdi_level": BDI_ORDER},
        color_discrete_map=BDI_COLORS,
        labels={"academic_year": "Academic Year", "bdi_level": "BDI Level"},
    )
    fig1.update_layout(plot_bgcolor="white", paper_bgcolor="white")
    st.plotly_chart(fig1, use_container_width=True)

with c2:
    st.subheader("Exam Score Distribution (Supporting Context)")
    fig2 = px.histogram(
        df_supp,
        x="Exam_Score",
        nbins=25,
        color_discrete_sequence=[NAVY],
        labels={"Exam_Score": "Exam Score"},
    )
    fig2.add_vline(
        x=df_supp["Exam_Score"].mean(),
        line_dash="dash",
        line_color=TEAL,
        annotation_text=f"Mean: {df_supp['Exam_Score'].mean():.1f}",
    )
    fig2.update_layout(plot_bgcolor="white", paper_bgcolor="white")
    st.plotly_chart(fig2, use_container_width=True)
