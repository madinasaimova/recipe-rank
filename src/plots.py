"""Matplotlib figures. Each function returns a Figure so it can be saved
to disk (pipeline) or shown with st.pyplot (Streamlit app)."""
from pathlib import Path

import pandas as pd
from matplotlib.figure import Figure

from src.analysis import get_top_n
from src.config import PLOTS_DIR


def plot_top20(recipe_stats: pd.DataFrame) -> Figure:
    top20 = get_top_n(recipe_stats, 20)
    fig = Figure(figsize=(12, 6))
    ax = fig.subplots()
    ax.bar(range(len(top20)), top20["final_score"], color="steelblue")
    ax.set_title("Top 20 Recipes by Final Score", fontsize=16)
    ax.set_xlabel("Recipe Rank")
    ax.set_ylabel("Final Score")
    ax.grid(axis="y", linestyle="--", alpha=0.5)
    fig.tight_layout()
    return fig


def plot_ratings_vs_popularity(recipe_stats: pd.DataFrame) -> Figure:
    fig = Figure(figsize=(10, 6))
    ax = fig.subplots()
    ax.scatter(
        recipe_stats["num_ratings"], recipe_stats["avg_rating"], alpha=0.2, s=10
    )
    ax.set_xscale("log")
    ax.set_title("Average Rating vs Number of Ratings", fontsize=16)
    ax.set_xlabel("Number of Ratings (log scale)")
    ax.set_ylabel("Average Rating")
    ax.grid(alpha=0.3)
    fig.tight_layout()
    return fig


def plot_ranking_comparison(recipe_stats: pd.DataFrame) -> Figure:
    top_avg = get_top_n(recipe_stats, 10, by="avg_rating")
    top_final = get_top_n(recipe_stats, 10, by="final_score")

    fig = Figure(figsize=(14, 6))
    axes = fig.subplots(1, 2)

    axes[0].bar(range(len(top_avg)), top_avg["avg_rating"], color="tomato")
    axes[0].set_title("Top 10 by Average Rating")
    axes[0].set_ylabel("Average Rating")

    axes[1].bar(range(len(top_final)), top_final["final_score"], color="seagreen")
    axes[1].set_title("Top 10 by Final Score")
    axes[1].set_ylabel("Final Score")

    for ax in axes:
        ax.grid(axis="y", linestyle="--", alpha=0.5)
    fig.tight_layout()
    return fig


def save_figure(fig: Figure, filename: str, plots_dir: Path = PLOTS_DIR) -> Path:
    """Save a figure into the plots folder and return its path."""
    plots_dir = Path(plots_dir)
    plots_dir.mkdir(parents=True, exist_ok=True)
    out = plots_dir / filename
    fig.savefig(out)
    return out
