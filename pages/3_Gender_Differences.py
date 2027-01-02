import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st
from common import *

st.set_page_config(page_title="Gender Differences", layout="wide")

def gender(d):
    st.header("Does depression severity differ by gender?")
    cnt, pct = row_pct(d, "gender", "bdi_level", ["Female", "Male"], BDI)
    size = cnt.sum(axis=1)
    st.write(f"Female n = {size['Female']}, male n = {size['Male']}. "
             "Percentages are within each gender because the groups are unequal.")
    a, b = st.columns(2)
    with a:
        f = go.Figure()
        for g, sign, c in [("Female", -1, "#B4537A"), ("Male", 1, "#3E6C9E")]:
            f.add_bar(y=BDI, x=sign * pct.loc[g], name=g, orientation="h", marker_color=c,
                      text=[f"{v:.1f}%" for v in pct.loc[g]], hoverinfo="name+y+text")
        top = max(pct.values.max() * 1.25, 10)
        ticks = list(range(-100, 101, 20))
        f.update_layout(barmode="relative", xaxis=dict(range=[-top, top], tickvals=ticks,
                        ticktext=[f"{abs(t)}%" for t in ticks]))
        show(f, "Butterfly chart: female and male", test_text(d, "gender", "bdi_level"))
    with b:
        f = go.Figure()
        for lv in BDI:
            f.add_scatter(x=pct[lv], y=[lv, lv], mode="lines", line_color="#C9CDD3",
                          showlegend=False, hoverinfo="skip")
        for g, c in [("Female", "#B4537A"), ("Male", "#3E6C9E")]:
            f.add_scatter(x=pct.loc[g], y=BDI, mode="markers", name=g,
                          marker=dict(size=16, color=c))
        f.update_layout(xaxis_title="Share within gender (%)", xaxis_rangemode="tozero")
        show(f, "Gap between genders at each level", "A longer line means a bigger gap.")

d = sidebar("3", False)
gender(d)
context()
show(px.sunburst(load_perf().value_counts("Gender").reset_index(), path=["Gender"], values="count"), "Gender balance", "Context only.")
finish(d, "3_gender_differences.csv", "Gender differences are statistically significant but small in the full sample. Report the unequal group sizes.")
