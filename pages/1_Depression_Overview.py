import pandas as pd
import plotly.express as px
import streamlit as st
from common import *

def depression():
    header("Depression among undergraduate students",
           "Does depression severity differ between academic years?")
    d = selection()
    cards([("Students", len(d)), ("Severe depression", f"{(d.bdi_level == 'Severe').mean():.1%}"),
           ("Mean exam score*", f"{perf.Exam_Score.mean():.2f}")])
    a, b = st.columns([3, 2])
    t = pd.crosstab(d.academic_year, d.bdi_level).reindex(columns=BDI, fill_value=0)
    fig = px.bar(t, x="Year " + t.index.astype(str), y=BDI, color_discrete_map=COLORS, text_auto=True,
                 labels={"x": "Academic year", "value": "Students"})
    chart(a, "Severity by academic year", fig, chi_text(d, "academic_year", "bdi_level"))
    chart(b, "Exam scores*", px.histogram(perf, x="Exam_Score", color_discrete_sequence=[ACCENT]),
          "*Separate student performance dataset, not affected by the filters.")

depression()
