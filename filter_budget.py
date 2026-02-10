import pandas as pd

# credits.csv only has: cast, crew, id (no budget column).
# You need a dataset that has a 'budget' column (e.g. movies_metadata.csv or movies.csv).
# If your file with budget is named differently, change the filename below.

# Option A: If you have a movies file with budget (e.g. movies_metadata.csv in same folder)
try:
    movies_df = pd.read_csv("movies_metadata.csv", low_memory=False)
except FileNotFoundError:
    # Option B: If budget is in another CSV, replace with your path/filename
    # movies_df = pd.read_csv("your_movies_file.csv")
    raise FileNotFoundError(
        "No 'movies_metadata.csv' found. credits.csv does not contain budget. "
        "Use a CSV that has a 'budget' column (and ideally 'id' to match credits)."
    )

# Ensure budget is numeric (ignore errors for non-numeric)
movies_df["budget"] = pd.to_numeric(movies_df["budget"], errors="coerce")

# All columns for movies whose budget was over a million dollars
budget_df = movies_df[movies_df["budget"] > 1_000_000].copy()

print(budget_df.shape)
