"""Main entry point for the Mental Health Analytics Dashboard."""

import streamlit as st

from utils.data_loader import (
    get_dataset_diagnostics,import streamlit as st
from common import load, load_perf

st.set_page_config(page_title="Mental Health Analytics Dashboard", layout="wide")
def home():
    df, perf = load(), load_perf()
    st.title("Mental health among undergraduate students")
    st.write("Depression severity by academic year, loneliness, gender and sleep.")
    for col, (label, value) in zip(st.columns(4), [
            ("Students", len(df)),
            ("Severe depression", f"{(df.bdi_level == 'Severe').mean():.1%}"),
            ("Female share", f"{(df.gender == 'Female').mean():.1%}"),
            ("Mean exam score (separate data)", f"{perf.Exam_Score.mean():.2f}")]):
        col.metric(label, value, border=True)
    st.write("Choose a research question in the sidebar.")

files = ["1_Depression_Overview", "2_Depression_and_Loneliness",
         "3_Gender_Differences", "4_Depression_and_Sleep"]
pages = [st.Page(home, title="Home", default=True)]
pages += [st.Page(f + ".py", title=f[2:].replace("_", " ")) for f in files]
st.navigation(pages).run()
    load_mental_health_data,
    load_performance_data,
)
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
    diag = get_dataset_diagnostics()
    missing = []
    if df_sci.empty:
        missing.append("primary mental health dataset (needs `bdi_level`, `ucla_level`, `sleep_duration`)")
    if df_perf.empty:
        missing.append("supporting performance dataset (needs `Exam_Score`, `Peer_Influence`, `Sleep_Hours`)")

    st.error("Could not load: " + " and ".join(missing) + ".")
    st.caption("CSV files detected in deployment environment:")
    st.code("\n".join(diag["found_csvs"]) if diag["found_csvs"] else "(none)")
    st.info(
        "If your files are present above, verify they are real CSVs (not Git LFS pointer stubs), "
        "then click **Manage app → Clear cache / Reboot app**."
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
