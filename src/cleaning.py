"""Cleaning of the raw interactions data."""
import pandas as pd


def clean_interactions(
    interactions: pd.DataFrame, drop_zero_ratings: bool = True
) -> pd.DataFrame:
    """Return a cleaned copy of the interactions table.

    Steps: coerce ratings to numeric, drop missing / out-of-range ratings,
    and drop duplicate (user, recipe) rows if user_id is available.

    drop_zero_ratings: in Food.com, a rating of 0 usually means "reviewed
    without rating", not a real 0-star score. Those rows are excluded by
    default so they don't drag averages down; set False to keep them.
    """
    df = interactions.copy()
    df["rating"] = pd.to_numeric(df["rating"], errors="coerce")
    df = df.dropna(subset=["recipe_id", "rating"])
    df = df[df["rating"].between(0, 5)]

    if drop_zero_ratings:
        df = df[df["rating"] > 0]

    if "user_id" in df.columns:
        df = df.drop_duplicates(subset=["user_id", "recipe_id"], keep="last")

    df["recipe_id"] = df["recipe_id"].astype(int)
    return df.reset_index(drop=True)
