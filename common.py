from pathlib import Path
import pandas as pd
import plotly.express as px
import streamlit as st
from scipy.stats import chi2_contingency, spearmanr

BDI = ["Minimal", "Mild", "Moderate", "Severe"]
UCLA = ["Low", "Moderate", "Moderately High", "High"]
COLORS = dict(zip(BDI, ["#A8DADC", "#57A7B3", "#2A6F97", "#1B3A5C"]))
ACCENT = "#2A6F97"

@st.cache_data
def load(column):
    """Find the CSV that contains this column, whatever the file is called."""
    for path in Path(__file__).parent.rglob("*.csv"):
        data = pd.read_csv(path)
        if column in data.columns:
            return data
    st.error(f"No CSV file with a '{column}' column was found next to app.py.")
    st.stop()

df, perf = load("bdi_level"), load("Exam_Score")

def header(title, statement):
    st.title(title)
    st.markdown(statement)

def cards(items):
    for col, (label, value) in zip(st.columns(len(items)), items):
        col.metric(label, value, border=True)

def chart(col, title, fig, note, y=None):
    with col.container(border=True):
        st.subheader(title)
        fig.update_layout(height=400, margin=dict(t=30, l=10, r=10, b=10), legend_title_text="")
        st.plotly_chart(fig, width="stretch")
        st.caption(note)

def p_text(p):
    return "p < 0.001" if p < 0.001 else f"p = {p:.3f}"

def chi_text(d, a, b):
    t = pd.crosstab(d[a], d[b])
    if min(t.shape) < 2:
        return "Too few groups selected to run a test."
    chi, p, dof, expected = chi2_contingency(t)
    v = (chi / (t.values.sum() * (min(t.shape) - 1))) ** 0.5
    result = "Significant" if p < 0.05 else "No significant"
    note = f"{result} association (χ²({dof}) = {chi:.2f}, {p_text(p)}, Cramér’s V = {v:.2f})."
    return note + (" Some groups are very small, so read with caution." if (expected < 5).any() else "")

def rho_text(d, col):
    if d.bdi_level_code.nunique() < 2 or d[col].nunique() < 2:
        return "Correlation not available for this selection."
    r, p = spearmanr(d.bdi_level_code, d[col])
    return f"Spearman ρ = {r:.3f}, {p_text(p)}."

def choose(label, column):
    options = sorted(df[column].unique())
    return st.sidebar.multiselect(label, options, options)

def selection(gender=True):
    d = df[df.academic_year.isin(choose("Academic year", "academic_year"))]
    if gender:
        d = d[d.gender.isin(choose("Gender", "gender"))]
    if d.empty:
        st.warning("No students match these filters.")
        st.stop()
    return d

def percent(d, a, b, rows, cols):
    t = pd.crosstab(d[a], d[b]).reindex(index=rows, columns=cols, fill_value=0)
    return t.div(t.sum(axis=1).replace(0, 1), axis=0) * 100
