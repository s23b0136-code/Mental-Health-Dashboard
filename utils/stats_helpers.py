"""Statistical tests and effect-size calculations for academic reporting."""

import numpy as np
import pandas as pd
from scipy import stats


def chi_square_summary(df: pd.DataFrame, col_a: str, col_b: str) -> dict:
    """Compute Pearson chi-square test and Cramér's V for two categorical columns."""
    sub = df[[col_a, col_b]].dropna()
    ct = pd.crosstab(sub[col_a], sub[col_b])
    if ct.shape[0] < 2 or ct.shape[1] < 2:
        return {"valid": False, "reason": "Insufficient categories after filtering."}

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
        "crosstab": ct,
    }


def spearman_summary(df: pd.DataFrame, col_x: str, col_y: str) -> dict:
    """Compute Spearman rank correlation for ordinal/numeric pairs."""
    sub = df[[col_x, col_y]].dropna()
    if len(sub) < 3:
        return {"valid": False, "reason": "Fewer than 3 observations after filtering."}
    rho, p_val = stats.spearmanr(sub[col_x], sub[col_y])
    return {
        "valid": True,
        "rho": float(rho),
        "p_value": float(p_val),
        "n": int(len(sub)),
    }


def format_p_value(p: float) -> str:
    """Format p-values cleanly for academic tables."""
    if pd.isna(p):
        return "N/A"
    return "< 0.001" if p < 0.001 else f"{p:.4f}"
