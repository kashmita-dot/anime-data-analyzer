Anime Data Analyzer 🎌

A Python project that fetches, cleans, and analyzes top-rated anime data using the Jikan API (an unofficial MyAnimeList API). Built as a hands-on exercise in working with real-world APIs, pandas, and data visualization.

What It Does


Fetches the top-rated anime list directly from MyAnimeList (via Jikan API)
Cleans and structures the data into a pandas DataFrame
Analyzes:

Top 10 anime by score
Most common genres among top-rated anime



Generates visual charts using matplotlib and seaborn
Exports the full dataset to a CSV for further exploration


Tech Stack


Python 3.13
requests — for API calls
pandas — for data cleaning and analysis
matplotlib / seaborn — for visualizations


How to Run


Clone this repository:


   git clone https://github.com/kashmita-dot/anime-data-analyzer.git
   cd anime-data-analyzer


Install dependencies:


   pip install requests pandas matplotlib seaborn


Run the script:


   python anime_analyzer.py

Output

Running the script generates:


top_anime_data.csv — the full dataset of fetched anime
top_10_anime_by_score.png — bar chart of highest-rated anime
top_genres.png — bar chart of most common genres


Sample Insights

The analyzer highlights which genres dominate the top-rated anime charts and which titles consistently score highest — useful for spotting trends in what audiences rate most highly over time.

Future Improvements


Genre-based recommender ("if you liked X, try Y")
Seasonal/yearly release trend analysis
Studio performance comparison
Interactive dashboard (Streamlit or Plotly Dash)


About

Built by Kashmita as part of an ongoing data analytics learning journey, combining Python, APIs, and a genuine love for anime.
