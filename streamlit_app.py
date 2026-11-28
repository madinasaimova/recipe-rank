import pandas as pd
import streamlit as st

from src.analysis import get_top_n
from src.loader import load_ranked_recipes
from src.plots import plot_ratings_vs_popularity, plot_ranking_comparison

st.set_page_config(page_title="Recipe Ranking System", page_icon="🍽️", layout="wide")
st.title("🍽️ Recipe Ranking System")


@st.cache_data
def get_data() -> pd.DataFrame:
    return load_ranked_recipes()


try:
    df = get_data()
except FileNotFoundError as err:
    st.error(str(err))
    st.stop()

# Top 20 table
st.subheader("🏆 Top 20 Recipes")
top20 = get_top_n(df, 20)
st.dataframe(top20, width="stretch")

# Bar chart
st.subheader("📊 Top 20 Final Scores")
st.bar_chart(top20.set_index("recipe_id")["final_score"])

# Analysis plots
st.subheader("📈 Analysis")
tab1, tab2 = st.tabs(["Ratings vs Popularity", "Ranking Methods"])
with tab1:
    st.pyplot(plot_ratings_vs_popularity(df))
with tab2:
    st.pyplot(plot_ranking_comparison(df))

# Search
st.subheader("🔍 Search Recipe")
recipe_id = st.selectbox("Choose Recipe ID", sorted(df["recipe_id"].unique()))
st.success(f"Recipe ID {recipe_id} found")
st.dataframe(df[df["recipe_id"] == recipe_id], width="stretch")
