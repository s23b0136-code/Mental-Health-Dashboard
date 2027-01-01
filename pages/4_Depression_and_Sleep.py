import pandas as pd
import plotly.express as px
import streamlit as st
from utils import (
    BDI_ORDER,
    NAVY,
    TEAL,
    apply_theme,
    chi2_summary,
    load_datasets,
    style_fig,
)

apply_theme(st.session_state.get("presentation_mode", False))
df_main, df_supp = load_datasets()

st.title("Problem 4: Depression and Sleep Patterns")
st.markdown(
    """
    <div class="callout-box">
        Sleep is an important part of students' lifestyles and may be associated with depression.
        Sleep hours from the supporting dataset provide lifestyle context.
    </div>
    """,
    unsafe_allow_html=True,
)

with st.sidebar:
    st.header("Filters — Problem 4")
    bdi_filter = st.multiselect("Filter BDI Levels (Heatmap)", BDI_ORDER, default=BDI_ORDER)

ct = pd.crosstab(df_main["sleep_duration"], df_main["bdi_level"])
cols = [c for c in BDI_ORDER if c in bdi_filter] or BDI_ORDER
ct = ct.reindex(columns=cols, fill_value=0)
chi2, p, v = chi2_summary(ct)

m1, m2, m3 = st.columns(3)
m1.metric("Chi-Square (Sleep Code × BDI)", f"{chi2:.2f} (p={p:.3f})" if chi2 is not None else "N/A")
m2.metric("Supporting Avg Sleep", f"{df_supp['Sleep_Hours'].mean():.2f} hrs")
m3.metric("Supporting Sleep Range", f"{df_supp['Sleep_Hours'].min()}–{df_supp['Sleep_Hours'].max()} hrs")

c1, c2 = st.columns(2)

with c1:
    st.subheader("Sleep Duration Code (0–5) vs. BDI Level (Main)")
    fig1 = px.imshow(
        ct,
        text_auto=True,
        color_continuous_scale=["#E6F4F1", TEAL, NAVY],
        labels={"x": "BDI Level", "y": "Sleep Duration Code", "color": "Students"},
    )
    st.plotly_chart(style_fig(fig1), use_container_width=True)

with c2:
    st.subheader("Sleep Hours Distribution (Supporting Context)")
    s_df = df_supp["Sleep_Hours"].value_counts().sort_index().reset_index()
    s_df.columns = ["Sleep_Hours", "Count"]
    s_df["Label"] = s_df["Sleep_Hours"].astype(str) + " hrs"
    fig2 = px.bar(
        s_df,
        x="Label",
        y="Count",
        text_auto=True,
        color_discrete_sequence=[NAVY],
        labels={"Label": "Sleep Hours per Night", "Count": "Students"},
    )
    st.plotly_chart(style_fig(fig2), use_container_width=True)

if chi2 is not None:
    sig_text = "statistically significant" if p < 0.05 else "not statistically significant at α = 0.05"
    st.markdown(
        f"""
        <div class="takeaway-box">
            <strong>Key Takeaway:</strong> The relationship between encoded <code>sleep_duration</code> and
            BDI severity is <strong>{sig_text}</strong> (χ² = {chi2:.2f}, p = {p:.4f}). In the supporting
            dataset, students average <strong>{df_supp['Sleep_Hours'].mean():.2f} hours</strong> per night.
        </div>
        """,
        unsafe_allow_html=True,
    )
