"""Consistent UI/UX styling and Plotly palette helpers."""

import streamlit as st

PALETTE = {
    "primary_blue": "#3B82F6",
    "deep_blue": "#1E3A8A",
    "light_purple": "#8B5CF6",
    "soft_purple": "#EDE9FE","""Consistent UI/UX styling, palettes, and layout helpers."""

import streamlit as st

PALETTE = {
    "primary_blue": "#3B82F6",
    "deep_blue": "#1E3A8A",
    "light_purple": "#8B5CF6",
    "soft_purple": "#EDE9FE",
    "subtle_teal": "#0D9488",
    "bg_canvas": "#F8FAFC",
    "card_bg": "#FFFFFF",
    "border": "#E2E8F0",
    "text_main": "#0F172A",
    "text_muted": "#475569",
}

BDI_ORDER = ["Minimal", "Mild", "Moderate", "Severe"]
BDI_COLORS = {
    "Minimal": "#0D9488",
    "Mild": "#3B82F6",
    "Moderate": "#8B5CF6",
    "Severe": "#1E3A8A",
}

UCLA_ORDER = ["Low", "Moderate", "Moderately High", "High"]


def apply_theme() -> None:
    """Apply consistent academic CSS across all pages."""
    st.markdown(
        f"""
        <style>
            .stApp {{
                background-color: {PALETTE["bg_canvas"]};
                color: {PALETTE["text_main"]};
            }}
            .block-container {{
                padding-top: 1.4rem;
                padding-bottom: 2.5rem;
                max-width: 1280px;
            }}
            .hero-card {{
                background: linear-gradient(135deg, #FFFFFF 0%, #F5F3FF 55%, #EFF6FF 100%);
                border: 1px solid {PALETTE["border"]};
                border-left: 5px solid {PALETTE["light_purple"]};
                border-radius: 12px;
                padding: 1.25rem 1.5rem;
                margin-bottom: 1rem;
            }}
            .kpi-card {{
                background: {PALETTE["card_bg"]};
                border: 1px solid {PALETTE["border"]};
                border-top: 4px solid {PALETTE["primary_blue"]};
                border-radius: 10px;
                padding: 0.9rem 1.1rem;
                box-shadow: 0 1px 2px rgba(15, 23, 42, 0.04);
            }}
            .kpi-label {{
                font-size: 0.76rem;
                font-weight: 600;
                text-transform: uppercase;
                letter-spacing: 0.04em;
                color: {PALETTE["text_muted"]};
                margin-bottom: 0.25rem;
            }}
            .kpi-value {{
                font-size: 1.5rem;
                font-weight: 700;
                color: {PALETTE["text_main"]};
                line-height: 1.2;
            }}
            .kpi-sub {{
                font-size: 0.78rem;
                color: {PALETTE["subtle_teal"]};
                margin-top: 0.2rem;
            }}
            .caption-note {{
                background-color: #F1F5F9;
                border-left: 3px solid {PALETTE["subtle_teal"]};
                padding: 0.65rem 0.95rem;
                border-radius: 0 6px 6px 0;
                font-size: 0.88rem;
                color: {PALETTE["text_main"]};
                margin-top: -0.25rem;
                margin-bottom: 1rem;
            }}
            .lineage-note {{
                background-color: #F5F3FF;
                border: 1px solid #DDD6FE;
                border-left: 4px solid {PALETTE["light_purple"]};
                padding: 0.75rem 1rem;
                border-radius: 6px;
                font-size: 0.88rem;
                margin-bottom: 1rem;
            }}
        </style>
        """,
        unsafe_allow_html=True,
    )


def render_kpi_row(metrics: list[tuple[str, str, str]]) -> None:
    """Render KPI cards in equal columns."""
    cols = st.columns(len(metrics))
    for col, (label, value, sub) in zip(cols, metrics):
        with col:
            st.markdown(
                f"""
                <div class="kpi-card">
                    <div class="kpi-label">{label}</div>
                    <div class="kpi-value">{value}</div>
                    <div class="kpi-sub">{sub}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )


def render_section_header(num: int, title: str) -> None:
    """Render a numbered academic section header."""
    st.markdown(f"### {num}. {title}")


def render_data_lineage_notice() -> None:
    """Clarify that primary and supporting datasets are analysed independently."""
    st.markdown(
        """
        <div class="lineage-note">
            <strong>Methodological Notice:</strong> <code>Group_2_Science_Visualization_Dataset</code> (N = 500)
            and the student performance CSV (N = 500) share <strong>no student ID</strong>. They are
            <strong>not merged</strong>; supporting variables (<code>Exam_Score</code>, <code>Peer_Influence</code>,
            <code>Gender</code>, <code>Sleep_Hours</code>) are presented separately as context.
        </div>
        """,
        unsafe_allow_html=True,
    )
    "subtle_teal": "#0D9488",
    "bg_canvas": "#F8FAFC",
    "card_bg": "#FFFFFF",
    "border": "#E2E8F0",
    "text_main": "#0F172A",
    "text_muted": "#475569",
}

BDI_ORDER = ["Minimal", "Mild", "Moderate", "Severe"]
BDI_COLORS = {
    "Minimal": "#0D9488",
    "Mild": "#3B82F6",
    "Moderate": "#8B5CF6",
    "Severe": "#1E3A8A",
}

UCLA_ORDER = ["Low", "Moderate", "Moderately High", "High"]


def apply_theme() -> None:
    """Inject clean academic CSS across all pages."""
    st.markdown(
        f"""
        <style>
            .stApp {{
                background-color: {PALETTE["bg_canvas"]};
                color: {PALETTE["text_main"]};
            }}
            .block-container {{
                padding-top: 1.5rem;
                padding-bottom: 2.5rem;
                max-width: 1280px;
            }}
            .hero-card {{
                background: linear-gradient(135deg, #FFFFFF 0%, #F5F3FF 55%, #EFF6FF 100%);
                border: 1px solid {PALETTE["border"]};
                border-left: 5px solid {PALETTE["light_purple"]};
                border-radius: 12px;
                padding: 1.25rem 1.5rem;
                margin-bottom: 1rem;
            }}
            .kpi-card {{
                background: {PALETTE["card_bg"]};
                border: 1px solid {PALETTE["border"]};
                border-top: 4px solid {PALETTE["primary_blue"]};
                border-radius: 10px;
                padding: 0.9rem 1.1rem;
                box-shadow: 0 1px 2px rgba(15, 23, 42, 0.04);
            }}
            .kpi-label {{
                font-size: 0.78rem;
                font-weight: 600;
                text-transform: uppercase;
                letter-spacing: 0.04em;
                color: {PALETTE["text_muted"]};
                margin-bottom: 0.25rem;
            }}
            .kpi-value {{
                font-size: 1.55rem;
                font-weight: 700;
                color: {PALETTE["text_main"]};
                line-height: 1.2;
            }}
            .kpi-sub {{
                font-size: 0.78rem;
                color: {PALETTE["subtle_teal"]};
                margin-top: 0.2rem;
            }}
            .caption-note {{
                background-color: #F1F5F9;
                border-left: 3px solid {PALETTE["subtle_teal"]};
                padding: 0.6rem 0.9rem;
                border-radius: 0 6px 6px 0;
                font-size: 0.88rem;
                color: {PALETTE["text_main"]};
                margin-top: -0.3rem;
                margin-bottom: 1rem;
            }}
            .data-warning {{
                background-color: #F5F3FF;
                border: 1px solid #DDD6FE;
                border-left: 4px solid {PALETTE["light_purple"]};
                padding: 0.75rem 1rem;
                border-radius: 6px;
                font-size: 0.88rem;
                margin-bottom: 1rem;
            }}
        </style>
        """,
        unsafe_allow_html=True,
    )


def render_kpi_row(metrics: list[tuple[str, str, str]]) -> None:
    """Render a responsive row of KPI cards."""
    cols = st.columns(len(metrics))
    for col, (label, value, sub) in zip(cols, metrics):
        with col:
            st.markdown(
                f"""
                <div class="kpi-card">
                    <div class="kpi-label">{label}</div>
                    <div class="kpi-value">{value}</div>
                    <div class="kpi-sub">{sub}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )


def render_section_header(num: int, title: str) -> None:
    """Render a numbered academic section heading."""
    st.markdown(f"### {num}. {title}")


def render_data_lineage_notice() -> None:
    """Explain clearly that the two CSV files are analysed independently."""
    st.markdown(
        """
        <div class="data-warning">
            <strong>Data Lineage Note:</strong> <code>Group_2_Science_Visualization_Dataset</code> (n = 500) and
            <code>student performance.csv</code> (n = 500) do <strong>not</strong> share a student ID. They are
            <strong>not merged</strong>; supporting columns (<code>Exam_Score</code>, <code>Peer_Influence</code>,
            <code>Gender</code>, <code>Sleep_Hours</code>) are presented separately as contextual evidence.
        </div>
        """,
        unsafe_allow_html=True,
    )
