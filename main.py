from fastapi import FastAPI, HTTPException
import pickle
import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity

app = FastAPI()

# Load your processed data
# Note: Using 'movies_1.pkl' as seen in your notebook
movies = pickle.load(open('models/movies_list.pkl', 'rb'))
tfidf_matrix = pickle.load(open('models/tfidf_matrix.pkl', 'rb'))

indices = pd.Series(movies.index, index=movies['title']).drop_duplicates()

@app.get("/recommend/{movie_title}")
def get_recommendations(movie_title: str):
    if movie_title not in indices:
        raise HTTPException(status_code=404, detail="Movie not found")
    
    idx = indices[movie_title]
    sim_scores = cosine_similarity(tfidf_matrix[idx], tfidf_matrix).flatten()
    
    # Get top 5 recommendations
    similar_idx = sim_scores.argsort()[::-1][1:6]
    
    recommendations = []
    for i in similar_idx:
        recommendations.append({
            "title": movies.iloc[i].title,
            "movie_id": int(movies.iloc[i].movie_id) # movie_id is required for posters
        })
    
    return recommendations