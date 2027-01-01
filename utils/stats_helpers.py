"""Statistical tests and effect-size calculations."""

import numpy as np
import pandas as pd
from scipy import stats


def chi_square_summary(df: pd.DataFrame, col_a: str, col_b: str) -> dict:
    """Return Pearson chi-square test results and Cramér's V."""
    if df.empty or col_a not in df.columns or col_b not in df.columns:
        return {"valid": False}
    sub = df[[col_a, col_b]].dropna()
    ct = pd.crosstab(sub[col_a], sub[col_b])
    if ct.shape[0] < 2 or ct.shape[1] < 2:
        return {"valid": False}

    chi2, p_val, dof, _ = stats.chi2_contingency(ct)
    n = ct.to_numpy().sum()
    min_dim = min(ct.shape) - 1
    cramers_v = float(np.sqrt(chi2 / (n * min_dim))) if (n > 0 and min_dim > 0) else np.nan
    return {
        "valid": True,
        "chi2": float(chi2),
        "dof": int(dof),
        "p_value": float(p_val),
        "cramers_v": cramers_v,
        "n": int(n),
    }


def spearman_summary(df: pd.DataFrame, col_x: str, col_y: str) -> dict:
    """Return Spearman rank correlation and p-value."""
    if df.empty or col_x not in df.columns or col_y not in df.columns:
        return {"valid": False}
    sub = df[[col_x, col_y]].dropna()
    if len(sub) < 3:
        return {"valid": False}
    rho, p_val = stats.spearmanr(sub[col_x], sub[col_y])
    return {"valid": True, "rho": float(rho), "p_value": float(p_val), "n": int(len(sub))}


def format_p_value(p: float) -> str:
    """Format p-values cleanly for academic tables and KPIs."""
    if pd.isna(p):
        return "N/A"
    return "< 0.001" if p < 0.001 else f"{p:.4f}"
