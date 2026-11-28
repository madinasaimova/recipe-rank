"""Central configuration: paths and scoring parameters."""
from pathlib import Path

# Project root = parent of the src/ folder, so paths work from any cwd.
ROOT_DIR = Path(__file__).resolve().parent.parent

RAW_INTERACTIONS_PATH = ROOT_DIR / "data" / "raw" / "RAW_interactions.csv"
RANKED_RECIPES_PATH = ROOT_DIR / "data" / "processed" / "ranked_recipes.csv"
PLOTS_DIR = ROOT_DIR / "plots"

# Bayesian threshold m = this quantile of the number-of-ratings distribution.
POPULARITY_QUANTILE = 0.90
