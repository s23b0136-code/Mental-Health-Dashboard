import streamlit as st
import pandas as pd
import plotly.express as px
from utils import load_data, apply_custom_style, BDI_ORDER, UCLA_ORDER, PEER_ORDER, NAVY, TEAL

st.set_page_config(page_title="2. Depression & Loneliness", layout="wide")
apply_custom_style()

df_main, df_supp = load_data()

st.title("Problem 2: Relationship Between Depression and Loneliness")
st.info(
    "Depression and loneliness are mental health concerns that may be interconnected. "
    "Peer influence data from the separate student performance dataset provides social context."
)

c1, c2 = st.columns(2)

with c1:
    st.subheader("BDI Level vs. UCLA Loneliness Level (Main)")
    ct = pd.crosstab(df_main["bdi_level"], df_main["ucla_level"])
    ct = ct.reindex(index=BDI_ORDER, columns=UCLA_ORDER, fill_value=0)
    fig1 = px.imshow(
        ct,
        text_auto=True,
        color_continuous_scale=["#E6F4F1", TEAL, NAVY],
        labels={"x": "UCLA Loneliness Level", "y": "BDI Depression Level", "color": "Students"},
    )
    fig1.update_layout(plot_bgcolor="white", paper_bgcolor="white")
    st.plotly_chart(fig1, use_container_width=True)

with c2:
    st.subheader("Peer Influence Distribution (Supporting Context)")
    peer_counts = (
        df_supp["Peer_Influence"]
        .value_counts()
        .reindex(PEER_ORDER)
        .reset_index()
    )
    peer_counts.columns = ["Peer_Influence", "Count"]
    fig2 = px.bar(
        peer_counts,
        x="Peer_Influence",
        y="Count",
        text_auto=True,
        color="Peer_Influence",
        color_discrete_map={"Negative": "#E76F51", "Neutral": "#E9C46A", "Positive": TEAL},
        labels={"Peer_Influence": "Peer Influence"},
    )
    fig2.update_layout(showlegend=False, plot_bgcolor="white", paper_bgcolor="white")
    st.plotly_chart(fig2, use_container_width=True)
