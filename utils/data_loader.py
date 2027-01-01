"""Dataset loading, validation, and safe filtering helpers."""

from pathlib import Path
import pandas as pd
import streamlit as st

from utils.ui_theme import BDI_ORDER, UCLA_ORDER

BASE_DIR = Path(__file__).resolve().parent.parent
SCI_FILENAME = "Group_2_Science_Visualization_Dataset (2) (1) (1).csv"
PERF_FILENAME = "student performance.csv"


def _resolve_dataset_path(filename: str) -> Path:
    """Locate CSV inside data/ or project root, with case-insensitive fallback."""
    candidates = [
        BASE_DIR / "data" / filename,
        BASE_DIR / filename,
    ]
    for path in candidates:
        if path.exists():
            return path

    # Fallback: match by keyword in data/ or project root
    search_dirs = [BASE_DIR / "data", BASE_DIR]
    for directory in search_dirs:
        if not directory.exists():
            continue
        for csv_file in directory.glob("*.csv"):
            name_lower = csv_file.name.lower()
            if filename == PERF_FILENAME and (
                "studentperformance" in name_lower or "student performance" in name_lower
            ):
                return csv_file
            if filename == SCI_FILENAME and "group_2_science_visualization" in name_lower:
                return csv_file

    raise FileNotFoundError(f"Could not locate '{filename}' in data/ or project root.")


@st.cache_data(show_spinner=False)
def load_mental_health_data() -> pd.DataFrame:
    """Load and clean the primary mental health dataset (no fabricated values)."""
    path = _resolve_dataset_path(SCI_FILENAME)
    df = pd.read_csv(path).drop_duplicates().copy()

    df["bdi_level"] = pd.Categorical(
        df["bdi_level"].astype(str).str.strip(),
        categories=BDI_ORDER,
        ordered=True,
    )
    df["ucla_level"] = pd.Categorical(
        df["ucla_level"].astype(str).str.strip(),
        categories=UCLA_ORDER,
        ordered=True,
    )
    df["gender"] = df["gender"].astype(str).str.strip()
    df["academic_year"] = pd.to_numeric(df["academic_year"], errors="coerce").astype("Int64")
    df["sleep_duration"] = pd.to_numeric(df["sleep_duration"], errors="coerce")
    return df


@st.cache_data(show_spinner=False)
def load_performance_data() -> pd.DataFrame:
    """Load the supporting student performance dataset without altering rows."""
    path = _resolve_dataset_path(PERF_FILENAME)
    df = pd.read_csv(path).drop_duplicates().copy()
    df["Gender"] = df["Gender"].astype(str).str.strip()
    df["Peer_Influence"] = df["Peer_Influence"].astype(str).str.strip()
    df["Exam_Score"] = pd.to_numeric(df["Exam_Score"], errors="coerce")
    df["Sleep_Hours"] = pd.to_numeric(df["Sleep_Hours"], errors="coerce")
    return df
