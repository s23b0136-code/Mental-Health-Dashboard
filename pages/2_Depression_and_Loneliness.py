import pandas as pd
import plotly.express as px
import streamlit as st
from utils import (
    BDI_ORDER,
    NAVY,
    PEER_ORDER,
    TEAL,
    UCLA_ORDER,
    apply_theme,
    chi2_summary,
    load_datasets,
    style_fig,
)

apply_theme(st.session_state.get("presentation_mode", False))
df_main, df_supp = load_datasets()

st.title("Problem 2: Relationship Between Depression and Loneliness")
st.markdown(
    """
    <div class="callout-box">
        Depression and loneliness are mental health concerns that may be interconnected.
        Peer influence data from the supporting dataset provides social context.
    </div>
    """,
    unsafe_allow_html=True,
)

with st.sidebar:
    st.header("Filters — Problem 2")
    focus_bdi = st.selectbox("Focus BDI Level (Metric)", ["All"] + BDI_ORDER)
    heatmap_norm = st.radio("Heatmap Values", ["Counts", "Row %"])

ct = pd.crosstab(df_main["bdi_level"], df_main["ucla_level"]).reindex(
    index=BDI_ORDER, columns=UCLA_ORDER, fill_value=0
)
chi2, p, v = chi2_summary(ct)

m1, m2, m3 = st.columns(3)
m1.metric("Chi-Square (BDI × UCLA)", f"{chi2:.2f} (p={p:.4f})")
m2.metric("Effect Size (Cramér's V)", f"{v:.2f}")
if focus_bdi == "All":
    m3.metric("High UCLA Loneliness", f"{(df_main['ucla_level'] == 'High').sum()}")
else:
    m3.metric(f"{focus_bdi} BDI Students", f"{int(ct.loc[focus_bdi].sum())}")

c1, c2 = st.columns(2)

with c1:
    st.subheader("BDI Level vs. UCLA Loneliness Level (Main)")
    if heatmap_norm == "Row %":
        heat_df = (ct.div(ct.sum(axis=1).replace(0, 1), axis=0) * 100).round(1)
        fmt = ".1f"
        cbar_title = "Row %"
    else:
        heat_df = ct
        fmt = "d"
        cbar_title = "Students"

    fig1 = px.imshow(
        heat_df,
        text_auto=fmt,
        color_continuous_scale=["#E6F4F1", TEAL, NAVY],
        labels={"x": "UCLA Loneliness Level", "y": "BDI Level", "color": cbar_title},
    )
    st.plotly_chart(style_fig(fig1), use_container_width=True)

with c2:
    st.subheader("Peer Influence Distribution (Supporting Context)")
    peer_df = df_supp["Peer_Influence"].value_counts().reindex(PEER_ORDER).reset_index()
    peer_df.columns = ["Peer_Influence", "Count"]
    fig2 = px.bar(
        peer_df,
        x="Peer_Influence",
        y="Count",
        text_auto=True,
        color="Peer_Influence",
        color_discrete_map={"Negative": "#E76F51", "Neutral": "#E9C46A", "Positive": TEAL},
    )
    fig2.update_layout(showlegend=False)
    st.plotly_chart(style_fig(fig2), use_container_width=True)

st.markdown(
    f"""
    <div class="takeaway-box">
        <strong>Key Takeaway:</strong> Depression and UCLA loneliness show a strong association
        (χ² = {chi2:.2f}, p = {p:.4e}, Cramér's V = {v:.2f}). In the supporting dataset,
        positive and neutral peer influence make up the majority of students.
    </div>
    """,
    unsafe_allow_html=True,
)
