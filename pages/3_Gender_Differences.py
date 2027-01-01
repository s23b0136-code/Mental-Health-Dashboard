import streamlit as st
import pandas as pd
import plotly.express as px
from utils import load_data, apply_custom_style, BDI_ORDER, BDI_COLORS, NAVY, TEAL

st.set_page_config(page_title="3. Gender Differences", layout="wide")
apply_custom_style()

df_main, df_supp = load_data()

st.title("Problem 3: Gender Differences in Depression")
st.info(
    "Depression severity may differ between male and female undergraduate students. "
    "The gender profile of the separate student performance dataset provides supporting context."
)

c1, c2 = st.columns(2)

with c1:
    st.subheader("Depression Severity by Gender — 100% Stacked (Main)")
    ct_pct = pd.crosstab(df_main["gender"], df_main["bdi_level"], normalize="index") * 100
    ct_pct = ct_pct.reindex(columns=BDI_ORDER, fill_value=0).reset_index()
    melted = ct_pct.melt(id_vars="gender", var_name="bdi_level", value_name="Percentage")
    fig1 = px.bar(
        melted,
        x="gender",
        y="Percentage",
        color="bdi_level",
        barmode="stack",
        text=melted["Percentage"].round(1).astype(str) + "%",
        category_orders={"bdi_level": BDI_ORDER},
        color_discrete_map=BDI_COLORS,
        labels={"gender": "Gender", "bdi_level": "BDI Level", "Percentage": "Percentage (%)"},
    )
    fig1.update_layout(plot_bgcolor="white", paper_bgcolor="white", yaxis_range=[0, 100])
    st.plotly_chart(fig1, use_container_width=True)

with c2:
    st.subheader("Gender Count (Supporting Context)")
    gender_counts = df_supp["Gender"].value_counts().reset_index()
    gender_counts.columns = ["Gender", "Count"]
    fig2 = px.bar(
        gender_counts,
        x="Gender",
        y="Count",
        text_auto=True,
        color="Gender",
        color_discrete_map={"Male": NAVY, "Female": TEAL},
    )
    fig2.update_layout(showlegend=False, plot_bgcolor="white", paper_bgcolor="white")
    st.plotly_chart(fig2, use_container_width=True)
