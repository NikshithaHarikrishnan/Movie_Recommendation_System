import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import pickle
import os

DATA_DIR = "app/data"
CSV_PATH = os.path.join(DATA_DIR, "movies.csv")
MOVIES_PKL = os.path.join(DATA_DIR, "movies.pkl")
SIMILARITY_PKL = os.path.join(DATA_DIR, "similarity.pkl")

def create_combined_features(row):
    """Combines selected features into a single string."""
    features = []
    for col in ['genres', 'keywords', 'cast', 'crew', 'overview']:
        if pd.notna(row[col]):
            features.append(str(row[col]))
    return " ".join(features)

def train_and_save_model():
    print("Loading dataset...")
    if not os.path.exists(CSV_PATH):
        print(f"Error: {CSV_PATH} not found. Please run download_data.py first.")
        return

    movies_df = pd.read_csv(CSV_PATH)
    
    # Fill NAs
    for feature in ['genres', 'keywords', 'cast', 'crew', 'overview']:
        if feature in movies_df.columns:
            movies_df[feature] = movies_df[feature].fillna('')
    
    print("Combining features...")
    movies_df['combined_features'] = movies_df.apply(create_combined_features, axis=1)
    
    print("Applying TF-IDF Vectorization...")
    # Using stop_words='english' and max_features to limit size if dataset is huge
    vectorizer = TfidfVectorizer(stop_words='english', max_features=5000)
    feature_vectors = vectorizer.fit_transform(movies_df['combined_features'])
    
    print("Computing Cosine Similarity...")
    similarity = cosine_similarity(feature_vectors)
    
    # We only need specific columns for the app to keep memory low
    columns_to_keep = ['title', 'genres', 'overview', 'vote_average', 'popularity', 'release_date']
    # id might be useful for future poster lookups, but our app currently uses movie title searches.
    if 'id' in movies_df.columns:
        columns_to_keep.append('id')
    
    # Ensure columns exist before keeping them
    columns_to_keep = [col for col in columns_to_keep if col in movies_df.columns]
    
    final_df = movies_df[columns_to_keep]
    
    print(f"Saving artifacts to {DATA_DIR}...")
    with open(MOVIES_PKL, 'wb') as f:
        pickle.dump(final_df, f)
        
    with open(SIMILARITY_PKL, 'wb') as f:
        pickle.dump(similarity, f)
        
    print("Model training and saving completed successfully!")

if __name__ == "__main__":
    train_and_save_model()
