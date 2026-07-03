"""
Anime Data Analyzer
--------------------
A beginner-friendly project that:
1. Fetches top anime data from the Jikan API (free, no API key needed)
2. Stores it in a pandas DataFrame
3. Analyzes top anime by genre and rating
4. Visualizes the results

Author: Kashmita
"""

import requests      # lets Python send/receive data from the internet
import pandas as pd  # for organizing data into tables (DataFrames)
import matplotlib.pyplot as plt
import seaborn as sns
import time           # to avoid hitting the API too fast (rate limits)

# -----------------------------
# STEP 1: Understand the API call
# -----------------------------
# Jikan API docs: https://docs.api.jikan.moe/
# The endpoint below asks for the "top anime" list, sorted by score.
# An "endpoint" is just a specific URL that returns specific data.

BASE_URL = "https://api.jikan.moe/v4/top/anime"


def fetch_top_anime(pages=3):
    """
    Fetches multiple pages of top anime data.
    Jikan returns 25 results per page, so pages=3 gets ~75 anime.
    """
    all_anime = []

    for page in range(1, pages + 1):
        print(f"Fetching page {page}...")

        # requests.get() sends a "GET" request -> "please give me data"
        response = requests.get(BASE_URL, params={"page": page})

        # Always check if the request actually worked (status 200 = success)
        if response.status_code == 200:
            data = response.json()  # convert the response into a Python dict
            all_anime.extend(data["data"])  # "data" key holds the anime list
        else:
            print(f"Failed to fetch page {page}: {response.status_code}")

        time.sleep(1)  # Jikan asks for ~1 request/second to avoid rate limiting

    return all_anime


def clean_data(raw_anime_list):
    """
    Extracts only the fields we care about and puts them into a clean DataFrame.
    """
    records = []

    for anime in raw_anime_list:
        records.append({
            "title": anime.get("title"),
            "score": anime.get("score"),
            "rank": anime.get("rank"),
            "popularity": anime.get("popularity"),
            "episodes": anime.get("episodes"),
            "year": anime.get("year"),
            "type": anime.get("type"),  # TV, Movie, OVA, etc.
            "genres": ", ".join([g["name"] for g in anime.get("genres", [])]),
        })

    df = pd.DataFrame(records)
    return df


def analyze_top_by_rating(df, top_n=10):
    """Returns the top N anime sorted by score."""
    return df.sort_values(by="score", ascending=False).head(top_n)


def analyze_top_genres(df, top_n=10):
    """
    Splits combined genre strings into individual genres,
    then counts which genres appear most often among top-rated anime.
    """
    # Explode turns "Action, Drama" into two separate rows: Action / Drama
    genre_series = df["genres"].str.split(", ").explode()
    genre_counts = genre_series.value_counts().head(top_n)
    return genre_counts


def plot_top_rated(df):
    top10 = analyze_top_by_rating(df)
    plt.figure(figsize=(10, 6))
    sns.barplot(x="score", y="title", data=top10, palette="mako")
    plt.title("Top 10 Anime by Score")
    plt.xlabel("Score")
    plt.ylabel("")
    plt.tight_layout()
    plt.savefig("top_10_anime_by_score.png")
    plt.close()
    print("Saved chart: top_10_anime_by_score.png")


def plot_top_genres(df):
    genre_counts = analyze_top_genres(df)
    plt.figure(figsize=(10, 6))
    sns.barplot(x=genre_counts.values, y=genre_counts.index, palette="rocket")
    plt.title("Most Common Genres Among Top-Rated Anime")
    plt.xlabel("Count")
    plt.ylabel("Genre")
    plt.tight_layout()
    plt.savefig("top_genres.png")
    plt.close()
    print("Saved chart: top_genres.png")


if __name__ == "__main__":
    print("Starting Anime Analyzer...\n")

    raw_data = fetch_top_anime(pages=3)
    df = clean_data(raw_data)

    # Save the raw dataset so you can explore it later or reuse it
    df.to_csv("top_anime_data.csv", index=False)
    print(f"\nSaved {len(df)} anime records to top_anime_data.csv")

    print("\nTop 10 Anime by Score:")
    print(analyze_top_by_rating(df)[["title", "score", "type", "year"]])

    print("\nMost Common Genres:")
    print(analyze_top_genres(df))

    plot_top_rated(df)
    plot_top_genres(df)

    print("\nDone! Check the folder for your CSV and charts.")