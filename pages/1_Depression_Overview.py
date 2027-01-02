import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st
from common import *

st.set_page_config(page_title="Depression Overview", layout="wide")

def overview(d):
    st.header("How severe is depression, and does it differ by academic year?")
    a, b = st.columns([2, 3])
    n = d["bdi_level"].value_counts().reindex(BDI, fill_value=0)
    with a:
        f = go.Figure(go.Pie(labels=BDI, values=n, hole=.62, sort=False,
                             marker_colors=list(COL.values()), textinfo="percent"))
        f.add_annotation(text=f"{len(d)}<br>students", showarrow=False, font_size=20)
        show(f, "Severity distribution", f"Largest group: {n.idxmax()} ({n.max()} students).")
    with b:
        years = sorted(d["academic_year"].unique())
        cnt, pct = row_pct(d, "academic_year", "bdi_level", years, BDI)
        f = go.Figure()
        for lv in BDI:
            f.add_bar(y=[f"Year {y} (n={cnt.loc[y].sum()})" for y in years], x=pct[lv],
                      name=lv, orientation="h", marker_color=COL[lv],
                      text=[f"{v:.0f}%" if v >= 7 else "" for v in pct[lv]])
        f.update_layout(barmode="stack", xaxis_title="Share of year group (%)",
                        yaxis_autorange="reversed")
        show(f, "Severity by academic year", test_text(d, "academic_year", "bdi_level"))

d = sidebar("1", True)
overview(d)
context()
show(px.box(load_perf(), y="Exam_Score", points="outliers"), "Exam score spread", "Context only.")
finish(d, "1_depression_overview.csv", "Severity does not differ significantly by academic year in the full sample, so screening should reach every year.")
