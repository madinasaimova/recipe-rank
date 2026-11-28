"""Scoring logic: per-recipe stats, Bayesian rating and final score."""
import numpy as np
import pandas as pd

from src.config import POPULARITY_QUANTILE


def compute_recipe_stats(interactions: pd.DataFrame) -> pd.DataFrame:
    """Average rating and number of ratings for each recipe."""
    return (
        interactions.groupby("recipe_id")
        .agg(avg_rating=("rating", "mean"), num_ratings=("rating", "count"))
        .reset_index()
    )


def compute_scores(
    recipe_stats: pd.DataFrame, quantile: float = POPULARITY_QUANTILE
) -> tuple[pd.DataFrame, float, float]:
    """Add bayesian_score, popularity_factor and final_score.

    Returns (scored_dataframe, C, m) where C is the global mean rating and
    m the popularity threshold.
    """
    df = recipe_stats.copy()

    C = df["avg_rating"].mean()
    m = df["num_ratings"].quantile(quantile)

    v = df["num_ratings"]
    df["bayesian_score"] = (v / (v + m)) * df["avg_rating"] + (m / (v + m)) * C
    df["popularity_factor"] = np.log1p(v)
    df["final_score"] = df["bayesian_score"] * df["popularity_factor"]
    return df, C, m


def get_top_n(df: pd.DataFrame, n: int = 10, by: str = "final_score") -> pd.DataFrame:
    """Top-n recipes sorted by the given column (descending)."""
    return df.sort_values(by=by, ascending=False).head(n)
