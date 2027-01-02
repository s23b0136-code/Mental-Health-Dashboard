import pandas as pd
import plotly.express as px
import streamlit as st
from common import *

def sleep():
    header("Depression and sleep patterns", "Is sleep duration associated with depression severity?")
    d = selection()
    cards([("Students", len(d)), ("Most common sleep code", int(d.sleep_duration.mode()[0])),
           ("Mean sleep hours*", f"{perf.Sleep_Hours.mean():.2f}")])
    a, b = st.columns([3, 2])
    t = pd.crosstab(d.bdi_level, d.sleep_duration).reindex(index=BDI, fill_value=0)
    fig = px.imshow(t, text_auto=True, aspect="auto", color_continuous_scale="Teal",
                    labels=dict(x="sleep_duration code", y="Depression level", color="Students"))
    fig.update_xaxes(type="category")
    chart(a, "Students by depression level and sleep code", fig,
          chi_text(d, "bdi_level", "sleep_duration") + " " + rho_text(d, "sleep_duration"))
    h = perf.Sleep_Hours.value_counts().sort_index().reset_index()
    chart(b, "Sleep hours*", px.bar(h, x="Sleep_Hours", y="count", color_discrete_sequence=[ACCENT]),
          "*Separate dataset. The sleep code on the left is not a number of hours.")

sleep()
