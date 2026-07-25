import pandas as pd
import pickle
import os
import difflib
from app.utils import fetch_poster

DATA_DIR = "app/data"
MOVIES_PKL = os.path.join(DATA_DIR, "movies.pkl")
SIMILARITY_PKL = os.path.join(DATA_DIR, "similarity.pkl")

# Global variables for caching
_movies_df = None
_similarity = None

def load_data():
    """Loads the precomputed pickles."""
    global _movies_df, _similarity
    if _movies_df is not None and _similarity is not None:
        return _movies_df, _similarity
        
    if not os.path.exists(MOVIES_PKL) or not os.path.exists(SIMILARITY_PKL):
        raise FileNotFoundError("Pickle files not found. Please run train_model.py first.")
        
    with open(MOVIES_PKL, 'rb') as f:
        _movies_df = pickle.load(f)
        
    with open(SIMILARITY_PKL, 'rb') as f:
        _similarity = pickle.load(f)
        
    # Normalize popularity for hybrid scoring (Min-Max Scaling)
    if 'popularity' in _movies_df.columns:
        min_pop = _movies_df['popularity'].min()
        max_pop = _movies_df['popularity'].max()
        if max_pop > min_pop:
            _movies_df['normalized_popularity'] = (_movies_df['popularity'] - min_pop) / (max_pop - min_pop)
        else:
            _movies_df['normalized_popularity'] = 0.0
    else:
        _movies_df['normalized_popularity'] = 0.0
            
    return _movies_df, _similarity

def get_fuzzy_match(movie_name, movie_titles):
    """Finds the closest matching movie title using difflib."""
    matches = difflib.get_close_matches(movie_name, movie_titles, n=1, cutoff=0.5)
    if matches:
        return matches[0]
    return None

def recommend(movie_name, top_n=10, genre_filter="All", min_rating=0.0):
    """
    Recommends movies based on cosine similarity and popularity (Hybrid).
    """
    movies_df, similarity = load_data()
    titles = movies_df['title'].tolist()
    
    # Fuzzy Search
    closest_match = get_fuzzy_match(movie_name, titles)
    if not closest_match:
        return None, f"Movie '{movie_name}' not found. Please try another search."
        
    # Get index of the closest match
    idx = movies_df[movies_df['title'] == closest_match].index[0]
    
    # Get similarity scores for all movies
    sim_scores = list(enumerate(similarity[idx]))
    
    # Calculate hybrid score: 0.7 * similarity + 0.3 * normalized_popularity
    hybrid_scores = []
    for i, sim in sim_scores:
        pop = movies_df.iloc[i]['normalized_popularity']
        hybrid_score = (0.7 * sim) + (0.3 * pop)
        hybrid_scores.append((i, hybrid_score))
        
    # Sort movies based on the hybrid scores
    hybrid_scores = sorted(hybrid_scores, key=lambda x: x[1], reverse=True)
    
    # Filter and extract top_n
    recommendations = []
    
    for i, score in hybrid_scores:
        if i == idx:
            continue # Skip the movie itself
            
        movie_data = movies_df.iloc[i]
        
        # Apply filters
        if genre_filter != "All" and pd.notna(movie_data.get('genres')):
            if genre_filter.lower() not in str(movie_data['genres']).lower():
                continue
                
        if movie_data.get('vote_average', 0) < min_rating:
            continue
            
        # Add to recommendations
        movie_id = movie_data.get('id', None)
        recommendations.append({
            "title": movie_data['title'],
            "genres": movie_data.get('genres', ''),
            "rating": round(movie_data.get('vote_average', 0), 1),
            "release_year": str(movie_data.get('release_date', ''))[:4],
            "overview": movie_data.get('overview', ''),
            "poster": fetch_poster(movie_data['title'], movie_id),
            "score": round(score, 3)
        })
        
        if len(recommendations) >= top_n:
            break
            
    return closest_match, recommendations
