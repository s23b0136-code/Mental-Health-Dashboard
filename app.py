"""Main entry point for the Mental Health Analytics Dashboard."""

import streamlit as st

from utils.data_loader import load_mental_health_data, load_performance_data
from utils.ui_theme import apply_theme, render_data_lineage_notice, render_kpi_row

st.set_page_config(
    page_title="Mental Health Analytics Dashboard",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded",
)

apply_theme()

df_sci = load_mental_health_data()
df_perf = load_performance_data()

with st.sidebar:
    st.markdown("## 🧠 Mental Health Analytics")
    st.caption("Undergraduate Group Project • 4 Research Modules")
    st.divider()
    st.markdown(
        """
        **Navigation**

        Select a module from the sidebar pages list:
        - 1. Depression Overview
        - 2. Depression & Loneliness
        - 3. Gender Differences
        - 4. Depression & Sleep
        """
    )
    st.divider()
    st.write(f"Primary Cohort (N): **{len(df_sci)}**")
    st.write(f"Supporting Cohort (N): **{len(df_perf)}**")

st.markdown(
    """
    <div class="hero-card">
        <h1 style="margin:0; font-size:1.9rem; color:#0F172A;">
            Mental Health Analysis Among Undergraduate Students
        </h1>
        <p style="margin:0.45rem 0 0 0; color:#475569; font-size:1rem;">
            Interactive analytics platform examining BDI depression severity, academic year patterns,
            UCLA loneliness, gender differences, and sleep duration—paired transparently with
            independent student performance context.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

render_data_lineage_notice()

if df_sci.empty or df_perf.empty:
    st.error(
        "One or both CSV datasets could not be detected. Ensure both CSV files are committed to "
        "`data/` or the repository root in GitHub (not Git LFS pointer stubs), then reboot the app."
    )
    st.stop()

severe_count = int((df_sci["bdi_level"] == "Severe").sum())
severe_pct = (severe_count / len(df_sci)) * 100
female_pct = (df_sci["gender"] == "Female").mean() * 100

render_kpi_row(
    [
        ("Primary Cohort (N)", f"{len(df_sci)}", "Complete BDI, UCLA & sleep records"),
        ("Severe BDI Share", f"{severe_pct:.1f}%", f"{severe_count} students"),
        ("Mean Exam Score", f"{df_perf['Exam_Score'].mean():.2f}", "Supporting dataset (independent)"),
        ("Mean Sleep Hours", f"{df_perf['Sleep_Hours'].mean():.2f} hrs", f"Female share (SCI): {female_pct:.1f}%"),
    ]
)

st.markdown("### Research Modules")
c1, c2 = st.columns(2)
with c1:
    st.info("**Page 1 — Depression Overview**\n\n`bdi_level` & `academic_year` + `Exam_Score` context.")
    st.info("**Page 3 — Gender Differences**\n\n`bdi_level` vs. `gender` (100% stacked & grouped) + `Gender` context.")
with c2:
    st.info("**Page 2 — Depression & Loneliness**\n\n`bdi_level` vs. `ucla_level` (Spearman & χ²) + `Peer_Influence` context.")
    st.info("**Page 4 — Depression & Sleep**\n\n`sleep_duration` vs. `bdi_level` (heatmap & box plot) + `Sleep_Hours` context.")
