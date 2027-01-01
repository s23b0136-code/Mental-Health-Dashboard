"""Dataset loading, validation, and resilient path resolution."""

from pathlib import Path
import pandas as pd
import streamlit as st

from utils.ui_theme import BDI_ORDER, UCLA_ORDER

BASE_DIR = Path(__file__).resolve().parent.parent
SCI_FILENAME = "Group_2_Science_Visualization_Dataset (2) (1) (1).csv"
PERF_FILENAME = "student performance.csv"

SCI_REQUIRED_COLS = {"bdi_level", "ucla_level", "sleep_duration"}
PERF_REQUIRED_COLS = {"Exam_Score", "Peer_Influence", "Sleep_Hours"}


def _all_csv_files() -> list[Path]:
    """Collect unique CSV files across BASE_DIR and CWD (including subdirectories)."""
    roots = [BASE_DIR, Path.cwd()]
    files: list[Path] = []
    seen: set[Path] = set()

    for root in roots:
        if not root.exists() or not root.is_dir():
            continue
        for p in sorted(root.rglob("*.csv")):
            if ".git" in p.parts:
                continue
            resolved = p.resolve()
            if resolved not in seen:
                seen.add(resolved)
                files.append(p)
    return files


def _resolve_dataset_path(kind: str, preferred_name: str) -> Path | None:
    """Resolve CSV by exact name, column signature, or filename keywords."""
    csvs = _all_csv_files()

    # 1. Exact filename match anywhere in repo/cwd
    for p in csvs:
        if p.name == preferred_name:
            return p

    # 2. Schema match (most reliable when files are renamed/truncated)
    required = SCI_REQUIRED_COLS if kind == "sci" else PERF_REQUIRED_COLS
    for p in csvs:
        try:
            cols = set(pd.read_csv(p, nrows=0).columns)
        except Exception:
            continue
        if required.issubset(cols):
            return p

    # 3. Keyword fallback
    for p in csvs:
        low = p.name.lower().replace("_", " ").replace("-", " ")
        if kind == "sci" and ("science visualization" in low or "bdi" in low):
            return p
        if kind == "perf" and ("studentperformance" in p.name.lower() or "student performance" in low or "performance" in low):
            return p

    return None


def get_dataset_diagnostics() -> dict:
    """Return paths and detected CSV files for troubleshooting."""
    return {
        "sci_path": _resolve_dataset_path("sci", SCI_FILENAME),
        "perf_path": _resolve_dataset_path("perf", PERF_FILENAME),
        "found_csvs": [str(p.relative_to(BASE_DIR)) if p.is_relative_to(BASE_DIR) else str(p) for p in _all_csv_files()],
    }


@st.cache_data(show_spinner=False)
def load_mental_health_data() -> pd.DataFrame:
    """Load and clean the primary mental health dataset."""
    path = _resolve_dataset_path("sci", SCI_FILENAME)
    if path is None:
        return pd.DataFrame()

    df = pd.read_csv(path).drop_duplicates().copy()
    if "bdi_level" in df.columns:
        df["bdi_level"] = pd.Categorical(
            df["bdi_level"].astype(str).str.strip(),
            categories=BDI_ORDER,
            ordered=True,
        )
    if "ucla_level" in df.columns:
        df["ucla_level"] = pd.Categorical(
            df["ucla_level"].astype(str).str.strip(),
            categories=UCLA_ORDER,
            ordered=True,
        )
    if "gender" in df.columns:
        df["gender"] = df["gender"].astype(str).str.strip()
    if "academic_year" in df.columns:
        df["academic_year"] = pd.to_numeric(df["academic_year"], errors="coerce").astype("Int64")
    if "sleep_duration" in df.columns:
        df["sleep_duration"] = pd.to_numeric(df["sleep_duration"], errors="coerce")
    return df


@st.cache_data(show_spinner=False)
def load_performance_data() -> pd.DataFrame:
    """Load and clean the supporting student performance dataset."""
    path = _resolve_dataset_path("perf", PERF_FILENAME)
    if path is None:
        return pd.DataFrame()

    df = pd.read_csv(path).drop_duplicates().copy()
    if "Gender" in df.columns:
        df["Gender"] = df["Gender"].astype(str).str.strip()
    if "Peer_Influence" in df.columns:
        df["Peer_Influence"] = df["Peer_Influence"].astype(str).str.strip()
    if "Exam_Score" in df.columns:
        df["Exam_Score"] = pd.to_numeric(df["Exam_Score"], errors="coerce")
    if "Sleep_Hours" in df.columns:
        df["Sleep_Hours"] = pd.to_numeric(df["Sleep_Hours"], errors="coerce")
    return df
