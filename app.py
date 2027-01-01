import streamlit as st
from utils import load_data, apply_custom_style

st.set_page_config(
    page_title="Student Mental Health Dashboard",
    page_icon="📊",
    layout="wide",
)
apply_custom_style()

df_main, df_supp = load_data()

st.title("Student Mental Health & Academic Context Dashboard")
st.markdown(
    "This multipage dashboard analyzes undergraduate depression patterns using "
    "**Group 2 Science Visualization Dataset** as the primary dataset and "
    "**Student Performance Factors** as supporting academic, social, demographic, and lifestyle context."
)

col1, col2, col3, col4 = st.columns(4)
col1.metric("Main Dataset Rows", f"{len(df_main):,}")
col2.metric("Supporting Dataset Rows", f"{len(df_supp):,}")
col3.metric("Severe BDI Students", f"{(df_main['bdi_level'] == 'Severe').sum()}")
col4.metric("Avg Exam Score (Supporting)", f"{df_supp['Exam_Score'].mean():.2f}")

st.subheader("Dashboard Structure")
st.markdown(
    """
    | Page | Problem Statement | Main Columns | Supporting Column | Charts |
    | :--- | :--- | :--- | :--- | :--- |
    | **1. Depression Distribution** | Depression Among Undergraduate Students | `bdi_level`, `academic_year` | `Exam_Score` | Stacked bar, Exam score histogram |
    | **2. Depression & Loneliness** | Relationship Between Depression and Loneliness | `bdi_level`, `ucla_level` | `Peer_Influence` | Heatmap, Peer influence bar chart |
    | **3. Gender Differences** | Gender Differences in Depression | `gender`, `bdi_level` | `Gender` | 100% stacked bar, Gender count chart |
    | **4. Depression & Sleep** | Depression and Sleep Patterns | `sleep_duration`, `bdi_level` | `Sleep_Hours` | Heatmap, Sleep hours bar chart |
    """
)
