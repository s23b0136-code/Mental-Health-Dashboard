"""Main entry point for the Undergraduate Mental Health Analytics Dashboard."""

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

# Sidebar branding
with st.sidebar:
    st.markdown("## 🧠 Mental Health Analytics")
    st.caption("Undergraduate Group Project • 4 Research Modules")
    st.divider()
    st.markdown(
        """
        **Navigation**

        Use the pages list above (or Streamlit's multipage sidebar) to open:
        - 1. Depression Overview
        - 2. Depression & Loneliness
        - 3. Gender Differences
        - 4. Depression & Sleep
        """
    )
    st.divider()
    st.markdown("**Cohort Sizes**")
    st.write(f"Mental Health Records: **{len(df_sci)}**")
    st.write(f"Performance Records: **{len(df_perf)}**")

# Hero header
st.markdown(
    """
    <div class="hero-card">
        <h1 style="margin:0; font-size:1.9rem; color:#0F172A;">
            Mental Health Analysis Among Undergraduate Students
        </h1>
        <p style="margin:0.45rem 0 0 0; color:#475569; font-size:1rem;">
            University-level interactive analytics platform examining BDI depression severity, academic year
            patterns, loneliness (UCLA), gender differences, and sleep duration—paired transparently with
            independent student performance context.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

render_data_lineage_notice()

if df_sci.empty or df_perf.empty:
    st.error(
        "One or both CSV datasets could not be loaded. Confirm that both CSV files are committed "
        "to `data/` or the repository root in GitHub (and not Git LFS pointer stubs), then click "
        "**Manage app → Reboot app**."
    )
    st.stop()

severe_count = int((df_sci["bdi_level"] == "Severe").sum())
severe_pct = (severe_count / len(df_sci)) * 100
female_pct = (df_sci["gender"] == "Female").mean() * 100
mean_exam = df_perf["Exam_Score"].mean()
mean_sleep_hrs = df_perf["Sleep_Hours"].mean()

render_kpi_row(
    [
        ("Primary Cohort (n)", f"{len(df_sci)}", "Complete BDI, UCLA & sleep records"),
        ("Severe BDI Share", f"{severe_pct:.1f}%", f"{severe_count} students"),
        ("Mean Exam Score", f"{mean_exam:.2f}", "Supporting dataset (independent)"),
        ("Mean Sleep Hours", f"{mean_sleep_hrs:.2f} hrs", f"Female share (SCI): {female_pct:.1f}%"),
    ]
)

st.markdown("### Group Research Modules")
col1, col2 = st.columns(2)
with col1:
    st.info(
        "**Page 1 — Depression Among Undergraduate Students**\n\n"
        "Analyses `bdi_level` distribution and differences across `academic_year`, "
        "with `Exam_Score` shown separately as academic context."
    )
    st.info(
        "**Page 3 — Gender Differences in Depression**\n\n"
        "Compares `bdi_level` across `gender` using 100% stacked and grouped charts, "
        "alongside independent `Gender` context from `student performance.csv`."
    )
with col2:
    st.info(
        "**Page 2 — Relationship Between Depression and Loneliness**\n\n"
        "Investigates `bdi_level` vs. `ucla_level` with Spearman and Chi-square tests, "
        "plus `Peer_Influence` context."
    )
    st.info(
        "**Page 4 — Depression and Sleep Patterns**\n\n"
        "Examines `sleep_duration` across `bdi_level` categories via heatmaps and box plots, "
        "plus `Sleep_Hours` context."
    )
