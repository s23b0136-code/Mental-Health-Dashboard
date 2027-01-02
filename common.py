from pathlib import Path
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st
from scipy.stats import chi2_contingency, spearmanr

BDI = ["Minimal", "Mild", "Moderate", "Severe"]
UCLA = ["Low", "Moderate", "Moderately High", "High"]
COL = dict(zip(BDI, ["#BFDBD6", "#6FAFA8", "#2F7B80", "#123F55"]))

@st.cache_data
def load():
    return pd.read_csv(Path(__file__).parent / "mental_health.csv")

def show(fig, title, note):
    fig.update_layout(title=title, template="plotly_white", height=430,
                      margin=dict(t=70, l=10, r=10, b=10), legend_title_text="")
    st.plotly_chart(fig, width="stretch", theme=None)
    st.caption(note)

def row_pct(d, a, b, rows, cols):
    n = pd.crosstab(d[a], d[b]).reindex(index=rows, columns=cols, fill_value=0)
    return n, n.div(n.sum(axis=1).replace(0, 1), axis=0) * 100

def test_text(d, a, b):
    t = pd.crosstab(d[a], d[b])
    if min(t.shape) < 2:
        return "Not enough groups in this selection to run a test."
    chi, p, dof, exp = chi2_contingency(t)
    v = (chi / (t.values.sum() * (min(t.shape) - 1))) ** 0.5
    word = "Significant" if p < 0.05 else "No significant"
    ptxt = "p < 0.001" if p < 0.001 else f"p = {p:.3f}"
    warn = " Some expected counts are below 5, so read with caution." if (exp < 5).any() else ""
    return f"{word} association: χ²({dof}) = {chi:.2f}, {ptxt}, Cramér’s V = {v:.2f}.{warn}"

def rho_text(d, col):
    if d["bdi_level_code"].nunique() < 2 or d[col].nunique() < 2:
        return "Spearman correlation not available."
    r, p = spearmanr(d["bdi_level_code"], d[col])
    return f"Spearman ρ = {r:.3f} ({'p < 0.001' if p < 0.001 else f'p = {p:.3f}'})."


def load_perf():
    return pd.read_csv(Path(__file__).parent / "student_performance.csv")

def sidebar(key, by_gender=True):
    df = load()
    yrs = sorted(df.academic_year.unique())
    years = st.sidebar.multiselect("Academic year", yrs, yrs, key=key + "y")
    sel = df[df.academic_year.isin(years)]
    if by_gender:
        g = st.sidebar.multiselect("Gender", ["Female", "Male"], ["Female", "Male"], key=key + "g")
        sel = sel[sel.gender.isin(g)]
    if sel.empty:
        st.warning("No students match. Select at least one option in each filter.")
        st.stop()
    st.caption(f"Showing {len(sel)} of {len(df)} students. Results show associations, not causes.")
    return sel

def finish(sel, name, conclusion):
    st.subheader("Conclusion")
    st.write(conclusion)
    st.download_button("Download filtered data", sel.to_csv(index=False), name, "text/csv")

def context():
    st.subheader("Supporting context")
    st.caption("From student_performance.csv, a separate dataset. Not linked to the students above.")
