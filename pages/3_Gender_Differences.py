import pandas as pd
import plotly.express as px
import streamlit as st
from common import *

def gender_page():
    header("Gender differences in depression",
           "Does depression severity differ between male and female students?")
    d = selection(gender=False)
    t = percent(d, "gender", "bdi_level", ["Female", "Male"], BDI)
    counts = d.gender.value_counts()
    cards([(f"{g} severe (n={counts.get(g, 0)})", f"{t.loc[g, 'Severe']:.1f}%") for g in t.index])
    a, b = st.columns([3, 2])
    fig = px.bar(t, x=t.index, y=BDI, color_discrete_map=COLORS, text_auto=".1f",
                 labels={"x": "Gender", "value": "Share within gender (%)"})
    chart(a, "Severity by gender (100% stacked)", fig, chi_text(d, "gender", "bdi_level"))
    g = perf.Gender.value_counts().reset_index()
    chart(b, "Gender count*", px.bar(g, x="Gender", y="count", text="count",
          color_discrete_sequence=[ACCENT]), "*Separate student performance dataset.")

gender_page()
