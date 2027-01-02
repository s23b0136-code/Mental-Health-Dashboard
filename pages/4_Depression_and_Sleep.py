import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st
from common import *

st.set_page_config(page_title="Depression and Sleep", layout="wide")

def sleep(d):
    st.header("Is the sleep duration code related to depression?")
    st.info("sleep_duration is a code from 0 to 5, not hours. Check your data dictionary "
            "before saying whether a higher code means more or less sleep.")
    a, b = st.columns(2)
    with a:
        g = d.groupby(["bdi_level", "sleep_duration"]).size().reset_index(name="n")
        g["pct"] = g["n"] / g.groupby("bdi_level")["n"].transform("sum") * 100
        f = px.scatter(g, x="sleep_duration", y="bdi_level", size="pct", color="pct",
                       category_orders={"bdi_level": BDI}, color_continuous_scale="Sunsetdark",
                       hover_data={"n": True, "pct": ":.1f"},
                       labels={"sleep_duration": "Sleep code", "bdi_level": "BDI level", "pct": "%"})
        show(f, "Bubble chart: sleep code within each level", test_text(d, "bdi_level", "sleep_duration"))
    with b:
        s = d.groupby("bdi_level")["sleep_duration"].agg(["mean", "sem", "count"]).reindex(BDI)
        f = go.Figure(go.Scatter(x=BDI, y=s["mean"], mode="markers", marker=dict(size=14, color="#B55A30"),
                                 error_y=dict(type="data", array=1.96 * s["sem"])))
        f.update_layout(yaxis_title="Mean sleep code", yaxis_rangemode="tozero")
        show(f, "Mean sleep code with 95% confidence interval", rho_text(d, "sleep_duration")
             + " The mean treats the codes as evenly spaced.")

d = sidebar("4", True)
sleep(d)
context()
show(px.histogram(load_perf(), x="Sleep_Hours"), "Reported sleep hours", "Context only.")
finish(d, "4_depression_and_sleep.csv", "The sleep code has a weak association with depression. Confirm the coding before stating a direction.")
