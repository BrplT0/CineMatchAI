import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity
import os


class MovieRecommender:
    def __init__(self, dataset_path="dataset/MovieLens-Latest-Small"):
        self.movies_path = os.path.join(dataset_path, "movies.csv")
        self.ratings_path = os.path.join(dataset_path, "ratings.csv")
        self.user_movie_matrix = None
        self.similarity_matrix = None
        self.movies_df = None

    def load_data(self):
        """Loads and merges the dataset."""
        if not os.path.exists(self.movies_path) or not os.path.exists(self.ratings_path):
            raise FileNotFoundError("Dataset files not found. Check path.")

        print("Loading datasets...")
        self.movies_df = pd.read_csv(self.movies_path)
        ratings_df = pd.read_csv(self.ratings_path)

        # Merge datasets on 'movieId' to combine metadata with ratings
        data = pd.merge(ratings_df, self.movies_df, on='movieId')

        print(f"Data loaded. Total records: {data.shape[0]}")
        return data

    def build_engine(self):
        """Prepares the recommendation engine by creating a pivot table and similarity matrix."""
        df = self.load_data()

        print("Creating user-item interaction matrix...")
        # Pivot Table: Rows -> Movie Titles, Columns -> User IDs, Values -> Ratings
        # We perform a fillna(0) because if a user hasn't rated a movie, it's a 0 vector.
        self.user_movie_matrix = df.pivot_table(index='title', columns='userId', values='rating').fillna(0)

        print(f"Matrix shape: {self.user_movie_matrix.shape}")
        print("Computing cosine similarity (this might take a moment)...")

        # Calculate similarity between movies (rows) based on user ratings
        self.similarity_matrix = cosine_similarity(self.user_movie_matrix)

        print("Engine built successfully.")

    def recommend(self, movie_title, num_recommendations=5):
        """Returns a list of recommended movies based on the provided title."""
        if self.similarity_matrix is None:
            raise Exception("Engine not built. Call build_engine() first.")

        # Check if movie exists in our matrix
        if movie_title not in self.user_movie_matrix.index:
            return [f"Movie '{movie_title}' not found in database."]

        # 1. Get the index of the movie
        movie_idx = self.user_movie_matrix.index.get_loc(movie_title)

        # 2. Get similarity scores for this movie (it's a row in the similarity matrix)
        similarity_scores = list(enumerate(self.similarity_matrix[movie_idx]))

        # 3. Sort movies based on similarity score (Highest first)
        # We skip the first one ([1:]) because it's the movie itself (100% match)
        sorted_scores = sorted(similarity_scores, key=lambda x: x[1], reverse=True)[1:num_recommendations + 1]

        # 4. Retrieve movie titles from indices
        recommendations = []
        for item in sorted_scores:
            idx = item[0]
            recommendations.append(self.user_movie_matrix.index[idx])

        return recommendations


# --- Quick Test Block ---
if __name__ == "__main__":
    recommender = MovieRecommender()
    recommender.build_engine()

    test_movie = "Toy Story (1995)"
    print(f"\nTesting recommendation for: {test_movie}")
    results = recommender.recommend(test_movie)

    for i, movie in enumerate(results, 1):
        print(f"{i}. {movie}")