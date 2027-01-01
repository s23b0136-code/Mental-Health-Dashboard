import streamlit as st
from utils import apply_theme, load_datasets

st.set_page_config(
    page_title="Student Mental Health Dashboard",
    page_icon="📊",
    layout="wide",
)

if "presentation_mode" not in st.session_state:
    st.session_state.presentation_mode = False

df_main, df_supp = load_datasets()


def overview_page():
    apply_theme(st.session_state.presentation_mode)

    top_left, top_right = st.columns([5, 1])
    with top_left:
        st.title("Student Mental Health & Academic Context Dashboard")
        st.caption(
            "Main Dataset: Group 2 Science Visualization (n = 500)  •  "
            "Supporting Dataset: Student Performance Factors (n = 6,607)"
        )
    with top_right:
        if st.button(
            "Exit Slides" if st.session_state.presentation_mode else "Presentation Mode",
            use_container_width=True,
        ):
            st.session_state.presentation_mode = not st.session_state.presentation_mode
            st.rerun()

    k1, k2, k3, k4 = st.columns(4)
    k1.metric("Main Dataset (n)", f"{len(df_main):,}")
    k2.metric("Supporting Dataset (n)", f"{len(df_supp):,}")
    k3.metric("Severe BDI Count", f"{(df_main['bdi_level'] == 'Severe').sum()}")
    k4.metric("Supporting Avg Exam Score", f"{df_supp['Exam_Score'].mean():.2f}")

    st.markdown(
        """
        <div class="callout-box">
            <strong>Analytical Design Note:</strong> Because the two datasets do not share a student ID,
            <code>Group_2_Science_Visualization_Dataset</code> is analyzed directly for cross-tabulations and
            significance tests, while <code>StudentPerformanceFactors</code> is presented as contextual
            benchmarks (academic, social, demographic, and lifestyle distributions).
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.subheader("Problem Statement & Column Mapping")
    mapping_rows = [
        {
            "Problem": "1. Depression Distribution",
            "Main Columns": "bdi_level, academic_year",
            "Supporting Column": "Exam_Score",
            "Visualizations": "Stacked bar, Exam score histogram",
        },
        {
            "Problem": "2. Depression & Loneliness",
            "Main Columns": "bdi_level, ucla_level",
            "Supporting Column": "Peer_Influence",
            "Visualizations": "Heatmap, Peer influence bar chart",
        },
        {
            "Problem": "3. Gender Differences",
            "Main Columns": "gender, bdi_level",
            "Supporting Column": "Gender",
            "Visualizations": "100% stacked bar, Gender count (Bar/Donut)",
        },
        {
            "Problem": "4. Depression & Sleep",
            "Main Columns": "sleep_duration, bdi_level",
            "Supporting Column": "Sleep_Hours",
            "Visualizations": "Heatmap, Sleep hours bar chart",
        },
    ]
    st.dataframe(mapping_rows, use_container_width=True, hide_index=True)

    st.subheader("Quick Jump for Live Q&A")
    q1, q2, q3, q4 = st.columns(4)
    if q1.button("Go to Problem 1", use_container_width=True):
        st.switch_page("pages/p1_depression.py")
    if q2.button("Go to Problem 2", use_container_width=True):
        st.switch_page("pages/p2_loneliness.py")
    if q3.button("Go to Problem 3", use_container_width=True):
        st.switch_page("pages/p3_gender.py")
    if q4.button("Go to Problem 4", use_container_width=True):
        st.switch_page("pages/p4_sleep.py")


pages = [
    st.Page(overview_page, title="Overview", icon="📊", default=True),
    st.Page("pages/p1_depression.py", title="1. Depression Distribution", icon="📉"),
    st.Page("pages/p2_loneliness.py", title="2. Depression & Loneliness", icon="🤝"),
    st.Page("pages/p3_gender.py", title="3. Gender Differences", icon="⚧"),
    st.Page("pages/p4_sleep.py", title="4. Depression & Sleep", icon="😴"),
]

nav = st.navigation(pages)

with st.sidebar:
    st.markdown("### Presenter Controls")
    toggle_val = st.toggle(
        "Presentation Mode (Hide Sidebar)",
        value=st.session_state.presentation_mode,
    )
    if toggle_val != st.session_state.presentation_mode:
        st.session_state.presentation_mode = toggle_val
        st.rerun()

nav.run()
