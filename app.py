import pandas as pd
import plotly.express as px
import streamlit as st
from common import *

st.set_page_config(page_title="Student Mental Health Dashboard", page_icon="📊", layout="wide")

def overview():
    header("Student mental health overview",
           "Depression among undergraduates, examined by academic year, loneliness, gender and sleep.")
    cards([("Students", len(df)), ("Moderate or severe", f"{df.bdi_level.isin(BDI[2:]).mean():.1%}"),
           ("Severe depression", f"{(df.bdi_level == 'Severe').mean():.1%}"),
           ("Female students", f"{(df.gender == 'Female').mean():.1%}")])
    n = df.bdi_level.value_counts().reindex(BDI).reset_index()
    fig = px.pie(n, names="bdi_level", values="count", hole=0.6, color="bdi_level",
                 color_discrete_map=COLORS, category_orders={"bdi_level": BDI})
    chart(st, "Overall depression severity", fig, "Use the sidebar to open each research problem.")

st.navigation([
    st.Page(overview, title="Overview", default=True),
    st.Page("1_Depression_Overview.py", title="1. Depression by year"),
    st.Page("2_Depression_and_Loneliness.py", title="2. Depression and loneliness"),
    st.Page("3_Gender_Differences.py", title="3. Gender differences"),
    st.Page("4_Depression_and_Sleep.py", title="4. Depression and sleep"),
]).run()
