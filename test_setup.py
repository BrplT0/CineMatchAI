import pandas as pd
import os

# Define file paths
DATA_PATH = "dataset/MovieLens-Latest-Small"
MOVIES_FILE = os.path.join(DATA_PATH, "movies.csv")
RATINGS_FILE = os.path.join(DATA_PATH, "ratings.csv")


def check_data():
    print("🕵️‍♂️ Checking Dataset Integrity...")

    # 1. Verify file existence
    if not os.path.exists(MOVIES_FILE) or not os.path.exists(RATINGS_FILE):
        print(f"❌ ERROR: Files not found!\nExpected path: {DATA_PATH}")
        print("Please ensure the 'dataset/MovieLens-Latest-Small' folder is placed correctly.")
        return

    # 2. Load data using Pandas
    try:
        movies = pd.read_csv(MOVIES_FILE)
        ratings = pd.read_csv(RATINGS_FILE)

        print("✅ SUCCESS! Data loaded successfully.\n")

        # 3. Display first 5 rows (Head)
        print(f"🎬 Total Movies: {len(movies)}")
        print("-" * 40)
        print(movies.head())

        print("\n" + "-" * 40)
        print(f"⭐ Total Ratings: {len(ratings)}")
        print("-" * 40)
        print(ratings.head())

    except Exception as e:
        print(f"❌ Critical Error loading CSV: {e}")


if __name__ == "__main__":
    check_data()