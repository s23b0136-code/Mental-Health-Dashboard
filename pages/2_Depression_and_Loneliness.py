import pandas as pd
import plotly.express as px
import streamlit as st
from common import *

def loneliness():
    header("Depression and loneliness", "How is depression severity related to loneliness?")
    d = selection()
    cards([("Students", len(d)),
           ("High or moderately high loneliness", f"{d.ucla_level.isin(UCLA[2:]).mean():.1%}")])
    a, b = st.columns([3, 2])
    fig = px.imshow(percent(d, "bdi_level", "ucla_level", BDI, UCLA), text_auto=".1f", aspect="auto",
                    color_continuous_scale="Blues",
                    labels=dict(x="Loneliness level", y="Depression level", color="Row %"))
    chart(a, "Loneliness within each depression level (%)", fig, rho_text(d, "ucla_level_code"))
    t = perf.Peer_Influence.value_counts().reset_index()
    chart(b, "Peer influence*", px.bar(t, x="Peer_Influence", y="count", text="count",
          color_discrete_sequence=[ACCENT]), "*Separate dataset, shown as social context only.")

loneliness()
