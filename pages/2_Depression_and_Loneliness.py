import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st
from common import *

st.set_page_config(page_title="Depression and Loneliness", layout="wide")

def loneliness(d):
    st.header("How is depression related to loneliness?")
    cnt, pct = row_pct(d, "bdi_level", "ucla_level", BDI, UCLA)
    a, b = st.columns(2)
    with a:
        f = px.imshow(pct, text_auto=".1f", aspect="auto",
                      color_continuous_scale=["#F4F2FA", "#4C3A8C"],
                      labels=dict(x="UCLA loneliness", y="BDI level", color="Row %"))
        show(f, "Loneliness within each depression level (%)", rho_text(d, "ucla_level_code"))
    with b:
        high = pct[["Moderately High", "High"]].sum(axis=1).where(cnt.sum(axis=1) > 0)
        f = go.Figure(go.Scatter(x=BDI, y=high, mode="lines+markers+text", fill="tozeroy",
                                 text=[f"{v:.0f}%" if pd.notna(v) else "" for v in high],
                                 textposition="top center", line_color="#4C3A8C"))
        f.update_layout(yaxis_range=[0, 100], yaxis_title="Students (%)", xaxis_title="BDI level")
        show(f, "Share with moderately high or high loneliness",
             test_text(d, "bdi_level", "ucla_level"))

d = sidebar("2", True)
loneliness(d)
context()
show(px.treemap(load_perf().value_counts("Peer_Influence").reset_index(), path=["Peer_Influence"], values="count"), "Peer influence", "Context only.")
finish(d, "2_depression_and_loneliness.csv", "Higher depression levels go with higher loneliness. Peer support is worth considering alongside screening.")
