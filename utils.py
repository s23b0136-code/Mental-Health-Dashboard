from pathlib import Path
import numpy as np
import pandas as pd
import plotly.express as px
import streamlit as st
from scipy.stats import chi2_contingency

BASE_DIR = Path(__file__).resolve().parent

MAIN_CSV_CANDIDATES = [
    BASE_DIR / "Group_2_Science_Visualization_Dataset (2) (1) (1).csv",
    BASE_DIR / "Group_2_Science_Visualization_Dataset (2) (1).csv",
    BASE_DIR / "Group_2_Science_Visualization_Dataset.csv",
]
SUPP_CSV_CANDIDATES = [
    BASE_DIR / "StudentPerformanceFactors (2) (1).csv",
    BASE_DIR / "StudentPerformanceFactors (2).csv",
    BASE_DIR / "StudentPerformanceFactors.csv",
]

BDI_ORDER = ["Minimal", "Mild", "Moderate", "Severe"]
UCLA_ORDER = ["Low", "Moderate", "Moderately High", "High"]
PEER_ORDER = ["Negative", "Neutral", "Positive"]

NAVY = "#17365D"
TEAL = "#2A9D8F"
BG_LIGHT = "#F7F9FC"

BDI_COLORS = {
    "Minimal": "#2A9D8F",
    "Mild": "#4EA8DE",
    "Moderate": "#E9C46A",
    "Severe": "#E76F51",
}


def _resolve_csv(candidates: list[Path], fallback_pattern: str) -> Path:
    for path in candidates:
        if path.exists():
            return path
    matches = sorted(BASE_DIR.glob(fallback_pattern))
    if matches:
        return matches[0]
    raise FileNotFoundError(
        f"Could not find dataset matching '{fallback_pattern}' in {BASE_DIR}"
    )


def apply_theme(presentation_mode: bool = False):
    sidebar_css = (
        """
        [data-testid="stSidebar"] {display: none !important;}
        [data-testid="collapsedControl"] {display: none !important;}
        """
        if presentation_mode
        else ""
    )
    st.markdown(
        f"""
        <style>
        /* Interactive light canvas */
        .stApp {{
            background:
                radial-gradient(circle at 12% 10%, rgba(42, 157, 143, 0.10), transparent 36%),
                radial-gradient(circle at 88% 18%, rgba(23, 54, 93, 0.08), transparent 40%),
                linear-gradient(180deg, #F7F9FC 0%, #EEF3F8 100%);
            color: #111827;
        }}

        /* Prevent dark-mode white-on-white inheritance */
        [data-testid="stAppViewContainer"] p,
        [data-testid="stAppViewContainer"] span,
        [data-testid="stAppViewContainer"] label,
        [data-testid="stAppViewContainer"] li {{
            color: #111827;
        }}

        h1, h2, h3 {{
            color: {NAVY} !important;
            font-weight: 700 !important;
            letter-spacing: -0.01em;
        }}

        /* KPI cards */
        div[data-testid="stMetric"] {{
            background-color: #FFFFFF;
            border: 1px solid #CBD5E1;
            border-left: 5px solid {TEAL};
            border-radius: 12px;
            padding: 14px 18px;
            box-shadow: 0 2px 8px rgba(23, 54, 93, 0.06);
            transition: transform 0.16s ease, box-shadow 0.16s ease, border-color 0.16s ease;
        }}
        div[data-testid="stMetric"]:hover {{
            transform: translateY(-3px);
            box-shadow: 0 8px 18px rgba(23, 54, 93, 0.13);
            border-left-color: {NAVY};
        }}
        div[data-testid="stMetricLabel"],
        div[data-testid="stMetricLabel"] * {{
            color: #334155 !important;
            font-weight: 600 !important;
            font-size: 0.9rem !important;
        }}
        div[data-testid="stMetricValue"],
        div[data-testid="stMetricValue"] * {{
            color: {NAVY} !important;
            font-weight: 800 !important;
        }}

        /* Problem statement & takeaway boxes */
        .callout-box {{
            background-color: #FFFFFF;
            border: 1px solid #CBD5E1;
            border-left: 5px solid {NAVY};
            border-radius: 10px;
            padding: 14px 18px;
            margin-bottom: 16px;
            color: #111827 !important;
            box-shadow: 0 2px 6px rgba(23, 54, 93, 0.05);
        }}
        .takeaway-box {{
            background-color: #E6F4F1;
            border: 1px solid #99D5CD;
            border-left: 5px solid {TEAL};
            border-radius: 10px;
            padding: 12px 16px;
            margin-top: 10px;
            color: #0F172A !important;
        }}

        /* Sidebar styling */
        [data-testid="stSidebar"] {{
            background-color: #FFFFFF;
            border-right: 1px solid #E2E8F0;
        }}
        [data-testid="stSidebar"] * {{
            color: #111827;
        }}

        /* Buttons */
        .stButton > button {{
            background-color: #FFFFFF;
            color: {NAVY} !important;
            border: 1px solid #CBD5E1;
            border-radius: 8px;
            font-weight: 600;
            transition: all 0.15s ease;
        }}
        .stButton > button:hover {{
            background-color: {NAVY};
            color: #FFFFFF !important;
            border-color: {NAVY};
        }}

        {sidebar_css}
        </style>
        """,
        unsafe_allow_html=True,
    )


@st.cache_data
def load_datasets():
    main_path = _resolve_csv(MAIN_CSV_CANDIDATES, "*Science_Visualization*.csv")
    supp_path = _resolve_csv(SUPP_CSV_CANDIDATES, "*StudentPerformance*.csv")

    df_main = pd.read_csv(main_path)
    df_supp = pd.read_csv(supp_path)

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


def style_fig(fig, height: int = 390):
    fig.update_layout(
        height=height,
        template="plotly_white",
        plot_bgcolor="#FFFFFF",
        paper_bgcolor="#FFFFFF",
        font=dict(color="#111827", size=12),
        title_font=dict(color=NAVY, size=15),
        xaxis=dict(
            title_font=dict(color="#111827"),
            tickfont=dict(color="#1F2937"),
            gridcolor="#E2E8F0",
            showline=True,
            linecolor="#CBD5E1",
        ),
        yaxis=dict(
            title_font=dict(color="#111827"),
            tickfont=dict(color="#1F2937"),
            gridcolor="#E2E8F0",
            showline=True,
            linecolor="#CBD5E1",
        ),
        legend=dict(
            font=dict(color="#111827"),
            bgcolor="rgba(255,255,255,0.9)",
            bordercolor="#E2E8F0",
            borderwidth=1,
        ),
        hoverlabel=dict(bgcolor=NAVY, font_color="#FFFFFF"),
        margin=dict(t=42, r=20, b=48, l=48),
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
