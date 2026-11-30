# Recipe Ranking System

A ranking system for online recipes built on the Food.com dataset. It scores recipes using both **quality** (ratings) and **popularity** (number of ratings), instead of relying on a simple average that can be misleading for recipes with only a few votes.

## Overview

The goal is to create a ranking that considers not only average ratings but also recipe popularity. A recipe with a single 5-star rating should not outrank one with hundreds of 4.8-star ratings.

## Dataset

[Food.com Recipes and Interactions](https://www.kaggle.com/datasets/shuyangli94/food-com-recipes-and-user-interactions) (Kaggle)

- 231,637 recipes
- 1,132,367 user interactions

Only `RAW_interactions.csv` is required by this project.

## Methodology

**Average Rating**

$$AR = \frac{\sum ratings}{n}$$

**Bayesian Rating**

$$BR = \frac{v}{v+m} \cdot R + \frac{m}{v+m} \cdot C$$

where:

| Symbol | Meaning |
|--------|---------|
| `R` | average rating of the recipe |
| `v` | number of ratings of the recipe |
| `C` | global average rating (mean over all recipes) |
| `m` | popularity threshold (90th percentile of number of ratings) |

**Proposed Score**

$$FinalScore = BR \times \log(1 + v)$$

This score rewards both quality and popularity.

**Data cleaning**

Ratings of `0` in Food.com mean a review was left without a star rating, so these rows are excluded before scoring (see `src/cleaning.py`, parameter `drop_zero_ratings`). Missing values, out-of-range ratings and duplicate (user, recipe) pairs are also removed.

## Project Structure

```
recipe-rank/
├── data/
│   ├── raw/
│   └── processed/
├── plots/
├── src/
│   ├── config.py
│   ├── loader.py
│   ├── cleaning.py
│   ├── analysis.py
│   ├── plots.py
│   └── ranking.py
├── streamlit_app.py
├── requirements.txt
└── README.md
```

| Path | Description |
|------|-------------|
| `data/raw/` | Input dataset (`RAW_interactions.csv`) |
| `data/processed/` | Output of the ranking pipeline (`ranked_recipes.csv`) |
| `plots/` | Generated charts |
| `src/config.py` | Paths and scoring parameters |
| `src/loader.py` | Reading and writing CSV files |
| `src/cleaning.py` | Cleaning the raw interactions |
| `src/analysis.py` | Statistics, Bayesian rating and final score |
| `src/plots.py` | Matplotlib figures |
| `src/ranking.py` | Pipeline entry point |
| `streamlit_app.py` | Streamlit dashboard |

## Getting Started

### Prerequisites

- Python 3.10 or newer
- Git

### 1. Clone the repository

```bash
git clone https://github.com/madinasaimova/recipe-rank
cd recipe-rank
```

### 2. Create and activate a virtual environment

```bash
python -m venv .venv

# macOS / Linux
source .venv/bin/activate

# Windows (PowerShell)
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Download the data

Download `RAW_interactions.csv` from the [Kaggle dataset](https://www.kaggle.com/datasets/shuyangli94/food-com-recipes-and-user-interactions), create the folder and place the file inside it:

```bash
mkdir -p data/raw
```

```
data/raw/RAW_interactions.csv
```

### 5. Run the ranking pipeline

Run from the project root:

```bash
python -m src.ranking
```

This cleans the data, computes the scores, saves `data/processed/ranked_recipes.csv` and writes the charts to `plots/`.

### 6. Launch the dashboard

```bash
streamlit run streamlit_app.py
```

Then open the URL shown in the terminal (usually http://localhost:8501).

## Visualizations

**Top 20 Recipes by Final Score**

![Top 20 Recipes by Final Score](plots/top20_recipes.png)

**Average Rating vs Number of Ratings**

![Average Rating vs Number of Ratings](plots/ratings_vs_popularity.png)

**Average Rating Ranking vs Final Score Ranking**

![Comparison of ranking methods](plots/comparison_ranking_methods.png)

## Results

The proposed ranking system produces more reliable rankings than a simple average rating because it balances score quality and popularity.

## Technologies

- Python
- Pandas
- NumPy
- Matplotlib
- Streamlit
