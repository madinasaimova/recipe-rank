"""Loading and saving of datasets."""
from pathlib import Path

import pandas as pd

from src.config import RANKED_RECIPES_PATH, RAW_INTERACTIONS_PATH


def load_interactions(path: Path = RAW_INTERACTIONS_PATH) -> pd.DataFrame:
    """Load the raw Food.com interactions CSV."""
    if not Path(path).exists():
        raise FileNotFoundError(
            f"Raw data not found at {path}. Download RAW_interactions.csv from "
            "the Food.com dataset on Kaggle and place it in data/raw/ "
            "(see README.md)."
        )
    return pd.read_csv(path)


def load_ranked_recipes(path: Path = RANKED_RECIPES_PATH) -> pd.DataFrame:
    """Load the ranked recipes produced by the ranking pipeline."""
    if not Path(path).exists():
        raise FileNotFoundError(
            f"Ranked recipes not found at {path}. "
            "Run `python -m src.ranking` first (see README.md)."
        )
    df = pd.read_csv(path)
    df["recipe_id"] = df["recipe_id"].astype(int)
    return df


def save_ranked_recipes(df: pd.DataFrame, path: Path = RANKED_RECIPES_PATH) -> None:
    """Save the ranked recipes CSV, creating the folder if needed."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(path, index=False)
