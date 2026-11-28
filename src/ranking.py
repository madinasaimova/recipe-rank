"""Pipeline entry point: load -> clean -> score -> save -> plot.

Run from the project root:  python -m src.ranking
"""
from src.analysis import compute_recipe_stats, compute_scores, get_top_n
from src.cleaning import clean_interactions
from src.loader import load_interactions, save_ranked_recipes
from src.plots import (
    plot_ratings_vs_popularity,
    plot_ranking_comparison,
    plot_top20,
    save_figure,
)


def main() -> None:
    print("Loading data...")
    interactions = clean_interactions(load_interactions())

    stats = compute_recipe_stats(interactions)
    ranked, C, m = compute_scores(stats)
    print(f"Global average C = {C:.3f}")
    print(f"Threshold m = {m:.3f}")

    print("\nTOP 10 RECIPES\n")
    print(
        get_top_n(ranked, 10)[
            ["recipe_id", "avg_rating", "num_ratings", "bayesian_score", "final_score"]
        ]
    )

    save_ranked_recipes(ranked)
    print("\nResults saved!")

    save_figure(plot_top20(ranked), "top20_recipes.png")
    print("Top 20 chart saved!")
    save_figure(plot_ratings_vs_popularity(ranked), "ratings_vs_popularity.png")
    print("Scatter plot saved!")
    save_figure(plot_ranking_comparison(ranked), "comparison_ranking_methods.png")
    print("Comparison chart saved!")


if __name__ == "__main__":
    main()
