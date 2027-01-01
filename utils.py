from pathlib import Path
import numpy as np
import pandas as pd
import plotly.express as px
import streamlit as st
from scipy.stats import chi2_contingency

BASE_DIR = Path(__file__).resolve().parent
MAIN_CSV = BASE_DIR / "Group_2_Science_Visualization_Dataset (2) (1) (1).csv"
SUPP_CSV = BASE_DIR / "StudentPerformanceFactors (2) (1).csv"

BDI_ORDER = ["Minimal", "Mild", "Moderate", "Severe"]
UCLA_ORDER = ["Low", "Moderate", "Moderately High", "High"]
PEER_ORDER = ["Negative", "Neutral", "Positive"]

NAVY = "#17365D"
TEAL = "#2A9D8F"
BG_LIGHT = "#F7F9FC"

BDI_COLORS = {
    "Minimal": "#2A9D8F",
    "Mild": "#64B5F6",
    "Moderate": "#E9C46A",
    "Severe": "#E76F51",
}


def apply_theme(presentation_mode: bool = False):
    sidebar_css = (
        """
        [data-testid="stSidebar"] {display: none;}
        [data-testid="collapsedControl"] {display: none;}
        """
        if presentation_mode
        else ""
    )
    st.markdown(
        f"""
        <style>
        .stApp {{
            background-color: {BG_LIGHT};
            color: #111827;
        }}
        h1, h2, h3 {{
            color: {NAVY};
        }}
        div[data-testid="stMetric"] {{
            background-color: #FFFFFF;
            border: 1px solid #E2E8F0;
            border-left: 4px solid {TEAL};
            border-radius: 10px;
            padding: 12px 16px;
        }}
        .callout-box {{
            background-color: #FFFFFF;
            border: 1px solid #CBD5E1;
            border-left: 5px solid {NAVY};
            border-radius: 10px;
            padding: 14px 18px;
            margin-bottom: 16px;
        }}
        .takeaway-box {{
            background-color: #EEF7F6;
            border: 1px solid #B7E4DF;
            border-radius: 10px;
            padding: 12px 16px;
            margin-top: 8px;
            color: #0F172A;
        }}
        {sidebar_css}
        </style>
        """,
        unsafe_allow_html=True,
    )


@st.cache_data
def load_datasets():
    df_main = pd.read_csv(MAIN_CSV)
    df_supp = pd.read_csv(SUPP_CSV)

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


def style_fig(fig, height: int = 380):
    fig.update_layout(
        height=height,
        plot_bgcolor="#FFFFFF",
        paper_bgcolor="#FFFFFF",
        font=dict(color="#111827"),
        margin=dict(t=40, r=20, b=45, l=45),
    )
    return fig


def chi2_summary(ct: pd.DataFrame):
    arr = ct.to_numpy()
    if arr.size == 0 or arr.sum() == 0 or min(arr.shape) < 2:
        return None, None, None
    chi2, p, _, _ = chi2_contingency(arr)
    n = arr.sum()
    k = min(arr.shape) - 1
    cramers_v = np.sqrt(chi2 / (n * k)) if n * k > 0 else 0.0
    return chi2, p, cramers_v
