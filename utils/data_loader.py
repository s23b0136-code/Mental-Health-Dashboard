"""Dataset loading, validation, and safe filtering helpers."""

from pathlib import Path
import pandas as pd
import streamlit as st

from utils.ui_theme import BDI_ORDER, UCLA_ORDER

BASE_DIR = Path(__file__).resolve().parent.parent
SCI_FILENAME = "Group_2_Science_Visualization_Dataset (2) (1) (1).csv"
PERF_FILENAME = "student performance.csv"


def _list_csv_candidates() -> list[Path]:"""Dataset loading, validation, and resilient path resolution."""

from pathlib import Path
import pandas as pd
import streamlit as st

from utils.ui_theme import BDI_ORDER, UCLA_ORDER

BASE_DIR = Path(__file__).resolve().parent.parent
SCI_FILENAME = "Group_2_Science_Visualization_Dataset (2) (1) (1).csv"
PERF_FILENAME = "student performance.csv"


def _candidate_csv_files() -> list[Path]:
    """Return unique CSV paths across repo root, data/, and current working directory."""
    roots = [
        BASE_DIR / "data",
        BASE_DIR,
        Path.cwd() / "data",
        Path.cwd(),
    ]
    files: list[Path] = []
    seen: set[Path] = set()
    for root in roots:
        if root.exists() and root.is_dir():
            for p in sorted(root.glob("*.csv")):
                resolved = p.resolve()
                if resolved not in seen:
                    seen.add(resolved)
                    files.append(p)
    return files


def _resolve_dataset_path(kind: str, preferred_name: str) -> Path | None:
    """Resolve CSV by exact name, keyword, or required column headers."""
    for root in (BASE_DIR / "data", BASE_DIR, Path.cwd() / "data", Path.cwd()):
        exact = root / preferred_name
        if exact.exists():
            return exact

    csvs = _candidate_csv_files()

    for p in csvs:
        low = p.name.lower().replace("_", " ")
        if kind == "sci" and ("science visualization" in low or "bdi" in low):
            return p
        if kind == "perf" and ("studentperformance" in p.name.lower() or "student performance" in low):
            return p

    for p in csvs:
        try:
            cols = set(pd.read_csv(p, nrows=0).columns)
        except Exception:
            continue
        if kind == "sci" and {"bdi_level", "ucla_level", "sleep_duration"}.issubset(cols):
            return p
        if kind == "perf" and {"Exam_Score", "Peer_Influence", "Sleep_Hours"}.issubset(cols):
            return p

    return None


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
    """Collect all CSV files in common locations (repo root, data/, cwd)."""
    search_roots = [
        BASE_DIR,
        BASE_DIR / "data",
        Path.cwd(),
        Path.cwd() / "data",
    ]
    found: list[Path] = []
    seen: set[Path] = set()
    for root in search_roots:
        if root.exists() and root.is_dir():
            for p in sorted(root.glob("*.csv")):
                resolved = p.resolve()
                if resolved not in seen:
                    seen.add(resolved)
                    found.append(p)
    return found


def _resolve_dataset_path(kind: str, preferred_name: str) -> Path | None:
    """Resolve dataset path by exact match first, then schema/keyword inspection."""
    for root in (BASE_DIR / "data", BASE_DIR, Path.cwd() / "data", Path.cwd()):
        exact = root / preferred_name
        if exact.exists():
            return exact

    csvs = _list_csv_candidates()

    # Keyword match first
    for p in csvs:
        low = p.name.lower().replace("_", " ")
        if kind == "sci" and ("science visualization" in low or "bdi" in low):
            return p
        if kind == "perf" and ("studentperformance" in p.name.lower() or "student performance" in low):
            return p

    # Header-based fallback (reads only the header row)
    for p in csvs:
        try:
            cols = set(pd.read_csv(p, nrows=0).columns)
        except Exception:
            continue
        if kind == "sci" and {"bdi_level", "ucla_level", "sleep_duration"}.issubset(cols):
            return p
        if kind == "perf" and {"Exam_Score", "Peer_Influence", "Sleep_Hours"}.issubset(cols):
            return p

    return None


def _empty_sci_df() -> pd.DataFrame:
    return pd.DataFrame(
        columns=[
            "gender",
            "academic_year",
            "sleep_duration",
            "bdi_level",
            "ucla_level",
            "bdi_level_code",
            "ucla_level_code",
        ]
    )


def _empty_perf_df() -> pd.DataFrame:
    return pd.DataFrame(columns=["Gender", "Peer_Influence", "Exam_Score", "Sleep_Hours"])


@st.cache_data(show_spinner=False)
def load_mental_health_data() -> pd.DataFrame:
    """Load and clean the primary mental health dataset without crashing on missing file."""
    path = _resolve_dataset_path("sci", SCI_FILENAME)
    if path is None:
        return _empty_sci_df()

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
    """Load the supporting student performance dataset without crashing on missing file."""
    path = _resolve_dataset_path("perf", PERF_FILENAME)
    if path is None:
        return _empty_perf_df()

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
