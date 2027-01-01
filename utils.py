import streamlit as st
import pandas as pd

MAIN_CSV = "Group_2_Science_Visualization_Dataset (2) (1) (1).csv"
SUPP_CSV = "StudentPerformanceFactors (2) (1).csv"

BDI_ORDER = ["Minimal", "Mild", "Moderate", "Severe"]
UCLA_ORDER = ["Low", "Moderate", "Moderately High", "High"]
PEER_ORDER = ["Negative", "Neutral", "Positive"]

NAVY = "#17365D"
TEAL = "#2A9D8F"
BDI_COLORS = {
    "Minimal": "#2A9D8F",
    "Mild": "#8ECAE6",
    "Moderate": "#E9C46A",
    "Severe": "#E76F51",
}


def apply_custom_style():
    st.markdown(
        f"""
        <style>
        .stApp {{
            background-color: #F7F9FC;
            color: #111827;
        }}
        h1, h2, h3 {{
            color: {NAVY};
        }}
        div[data-testid="stMetric"] {{
            background-color: #FFFFFF;
            border: 1px solid #E2E8F0;
            border-left: 4px solid {TEAL};
            padding: 12px 16px;
            border-radius: 8px;
        }}
        </style>
        """,
        unsafe_allow_html=True,
    )


@st.cache_data
def load_data():
    df_main = pd.read_csv(MAIN_CSV)
    df_supp = pd.read_csv(SUPP_CSV)

    # Enforce logical ordering for categorical columns
    df_main["bdi_level"] = pd.Categorical(
        df_main["bdi_level"], categories=BDI_ORDER, ordered=True
    )
    df_main["ucla_level"] = pd.Categorical(
        df_main["ucla_level"], categories=UCLA_ORDER, ordered=True
    )
    df_main["academic_year"] = df_main["academic_year"].astype(int)
    df_main["sleep_duration"] = df_main["sleep_duration"].astype(int)

    df_supp["Peer_Influence"] = pd.Categorical(
        df_supp["Peer_Influence"], categories=PEER_ORDER, ordered=True
    )
    return df_main, df_supp
