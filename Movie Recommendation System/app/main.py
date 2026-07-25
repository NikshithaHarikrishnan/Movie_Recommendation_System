import streamlit as st
import pandas as pd
from app.recommender import recommend, load_data
from app.utils import get_trending_movies

# --- PAGE CONFIGURATION ---
st.set_page_config(
    page_title="CineMatch AI",
    page_icon="🎬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- CUSTOM CSS (Netflix-inspired Dark UI) ---
def local_css():
    st.markdown("""
    <style>
        /* Main background and text */
        .stApp {
            background-color: #141414;
            color: #ffffff;
        }
        
        /* Headers */
        h1, h2, h3, h4, h5, h6 {
            color: #ffffff;
            font-family: 'Helvetica Neue', Helvetica, Arial, sans-serif;
            font-weight: 700;
        }
        
        /* Accents */
        .stButton>button {
            background-color: #E50914; /* Netflix Red */
            color: white;
            border-radius: 4px;
            border: none;
            padding: 0.5rem 2rem;
            font-weight: 600;
            transition: all 0.2s;
        }
        .stButton>button:hover {
            background-color: #f40612;
            transform: scale(1.05);
        }
        
        /* Movie Cards */
        .movie-card {
            background: #181818;
            border-radius: 8px;
            padding: 10px;
            margin: 10px 0;
            transition: transform 0.3s ease;
            cursor: pointer;
            box-shadow: 0 4px 6px rgba(0,0,0,0.3);
            height: 100%;
        }
        .movie-card:hover {
            transform: scale(1.05);
            z-index: 10;
        }
        .movie-card img {
            border-radius: 4px;
            width: 100%;
            height: auto;
        }
        .movie-title {
            font-size: 1rem;
            font-weight: bold;
            margin-top: 10px;
            text-align: center;
            overflow: hidden;
            text-overflow: ellipsis;
            white-space: nowrap;
        }
        .movie-rating {
            color: #46d369; /* Green rating */
            font-weight: bold;
            font-size: 0.9rem;
            text-align: center;
        }
        
        /* Expander styling */
        .streamlit-expanderHeader {
            color: #ffffff !important;
            background-color: #2b2b2b !important;
        }
    </style>
    """, unsafe_allow_html=True)

local_css()

# --- HEADER / HERO SECTION ---
st.markdown("<h1 style='text-align: center; font-size: 3.5rem; color: #E50914;'>CineMatch AI</h1>", unsafe_allow_html=True)
st.markdown("<h4 style='text-align: center; color: #a3a3a3;'>Discover your next favorite movie with AI-powered recommendations</h4>", unsafe_allow_html=True)
st.markdown("<br>", unsafe_allow_html=True)

# --- LOAD DATA ---
@st.cache_resource
def get_data():
    try:
        return load_data()
    except Exception as e:
        return None, None

movies_df, similarity = get_data()

if movies_df is None:
    st.error("Model data not found. Please run the setup scripts (`python download_data.py` and `python app/train_model.py`).")
    st.stop()

# --- SIDEBAR FILTERS ---
st.sidebar.image("https://via.placeholder.com/400x150/E50914/FFFFFF/?text=CineMatch+AI", use_container_width=True)
st.sidebar.markdown("### Recommendation Settings")

# Extract unique genres for the filter
all_genres = set()
for g_str in movies_df['genres'].dropna():
    for g in g_str.split():
        all_genres.add(g)
genre_options = ["All"] + sorted(list(all_genres))

selected_genre = st.sidebar.selectbox("Filter by Genre", genre_options)
min_rating = st.sidebar.slider("Minimum Rating", 0.0, 10.0, 0.0, 0.5)

st.sidebar.markdown("---")
st.sidebar.markdown("### About")
st.sidebar.info(
    "CineMatch AI uses a hybrid recommendation engine "
    "combining TF-IDF vectorization, Cosine Similarity, "
    "and OMDB-powered poster search to find movies tailored to your taste."
)

# --- MAIN CONTENT TABS ---
tab1, tab2 = st.tabs(["🔍 Recommendations", "🔥 Trending Now"])

with tab1:
    # --- SEARCH BAR ---
    search_query = st.text_input("Enter a movie title to get similar recommendations...", placeholder="e.g., The Matrix, Avengers, Inception")
    
    if st.button("Get Recommendations"):
        if search_query:
            with st.spinner("Analyzing cinematic patterns..."):
                matched_title, recs = recommend(
                    search_query, 
                    top_n=10, 
                    genre_filter=selected_genre, 
                    min_rating=min_rating
                )
                
                if recs is None:
                    # Not found
                    st.warning(matched_title)
                else:
                    st.success(f"Showing recommendations based on **{matched_title}**")
                    
                    if not recs:
                        st.info("No recommendations found with the current filters. Try relaxing them.")
                    else:
                        # Display in grid
                        cols = st.columns(5)
                        for idx, movie in enumerate(recs):
                            col = cols[idx % 5]
                            with col:
                                st.markdown(f"""
                                <div class="movie-card">
                                    <img src="{movie['poster']}" alt="{movie['title']}">
                                    <div class="movie-title" title="{movie['title']}">{movie['title']}</div>
                                    <div class="movie-rating">★ {movie['rating']}</div>
                                </div>
                                """, unsafe_allow_html=True)
                                with st.expander("Details"):
                                    st.write(f"**Year:** {movie['release_year']}")
                                    st.write(f"**Genres:** {movie['genres']}")
                                    st.write(f"**Match Score:** {movie['score']}")
                                    st.caption(movie['overview'])
        else:
            st.warning("Please enter a movie name first.")

with tab2:
    st.subheader("Trending Movies")
    trending = get_trending_movies()
    if not trending:
        st.write("No trending data available.")
    else:
        cols = st.columns(5)
        for idx, movie in enumerate(trending):
            col = cols[idx % 5]
            with col:
                st.markdown(f"""
                <div class="movie-card">
                    <img src="{movie['poster']}" alt="{movie['title']}">
                    <div class="movie-title" title="{movie['title']}">{movie['title']}</div>
                    <div class="movie-rating">★ {movie['rating']}</div>
                </div>
                """, unsafe_allow_html=True)
                with st.expander("Details"):
                    st.caption(movie['overview'])

# --- FOOTER ---
st.markdown("---")
st.markdown("<p style='text-align: center; color: #888;'>CineMatch AI &copy; 2024 | Built with Streamlit and scikit-learn</p>", unsafe_allow_html=True)
