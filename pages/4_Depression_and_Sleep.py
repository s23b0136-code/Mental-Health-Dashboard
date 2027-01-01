import streamlit as st
import pandas as pd
import plotly.express as px
from utils import load_data, apply_custom_style, BDI_ORDER, NAVY, TEAL

st.set_page_config(page_title="4. Depression & Sleep", layout="wide")
apply_custom_style()

df_main, df_supp = load_data()

st.title("Problem 4: Depression and Sleep Patterns")
st.info(
    "Sleep is an important part of students' lifestyles and may be associated with depression. "
    "Sleep hours from the separate student performance dataset provide lifestyle context."
)

c1, c2 = st.columns(2)

with c1:
    st.subheader("Sleep Duration (Encoded 0–5) vs. BDI Level (Main)")
    ct = pd.crosstab(df_main["sleep_duration"], df_main["bdi_level"])
    ct = ct.reindex(columns=BDI_ORDER, fill_value=0)
    fig1 = px.imshow(
        ct,
        text_auto=True,
        color_continuous_scale=["#E6F4F1", TEAL, NAVY],
        labels={"x": "BDI Depression Level", "y": "Sleep Duration Code", "color": "Students"},
    )
    fig1.update_layout(plot_bgcolor="white", paper_bgcolor="white")
    st.plotly_chart(fig1, use_container_width=True)

with c2:
    st.subheader("Sleep Hours Distribution (Supporting Context)")
    sleep_counts = (
        df_supp["Sleep_Hours"]
        .value_counts()
        .sort_index()
        .reset_index()
    )
    sleep_counts.columns = ["Sleep_Hours", "Count"]
    sleep_counts["Sleep_Hours"] = sleep_counts["Sleep_Hours"].astype(str) + " hrs"
    fig2 = px.bar(
        sleep_counts,
        x="Sleep_Hours",
        y="Count",
        text_auto=True,
        color_discrete_sequence=[NAVY],
        labels={"Sleep_Hours": "Sleep Hours per Night", "Count": "Number of Students"},
    )
    fig2.update_layout(plot_bgcolor="white", paper_bgcolor="white")
    st.plotly_chart(fig2, use_container_width=True)
