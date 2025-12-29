from fastapi import FastAPI, HTTPException, Query
from src.recommender import MovieRecommender
import uvicorn

# Initialize the Application
app = FastAPI(
    title="CineMatch AI API",
    description="A Collaborative Filtering Recommendation Engine powered by Scikit-Learn.",
    version="1.0.0"
)

# Global Recommender Instance
recommender = MovieRecommender()


@app.on_event("startup")
def startup_event():
    """
    Bootstrapping logic:
    Loads the dataset and computes the similarity matrix when the server starts.
    """
    print("🚀 Server starting up... Building Recommendation Engine...")
    recommender.build_engine()
    print("✅ Engine ready!")


@app.get("/")
def read_root():
    return {"message": "Welcome to CineMatch AI. Use /recommend?title=MovieName to get suggestions."}


@app.get("/recommend")
def get_recommendations(title: str = Query(..., description="The exact title of the movie (e.g., 'Toy Story (1995)')")):
    try:
        results = recommender.recommend(title)

        if results and "not found" in results[0]:
            raise HTTPException(status_code=404, detail=f"Movie '{title}' not found in the database.")

        return {
            "source_movie": title,
            "recommendations": results
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)