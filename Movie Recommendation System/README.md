# CineMatch AI 🎬

CineMatch AI is a professional, full-stack, AI-powered Movie Recommendation Web App built using Python and Streamlit. It features a modern, Netflix-inspired dark UI and leverages content-based filtering (TF-IDF Vectorization and Cosine Similarity) along with a hybrid scoring system to provide accurate movie recommendations.

## Features ✨

*   **Hybrid Recommendation Engine:** Recommends movies based on a combination of content similarity (genres, keywords, cast, crew, overview) and overall popularity.
*   **Fuzzy Search:** Typo-tolerant movie search (e.g., searching "avngers" will find "The Avengers").
*   **OMDB API Integration:** Fetches real-time movie posters with a built-in mock fallback if an API key is not provided.
*   **Netflix-Inspired Dark UI:** Premium aesthetic with responsive movie cards, hover animations, and custom styling.
*   **Interactive Filters:** Filter recommendations by minimum rating and genre.
*   **Trending Section:** Discover what's popular right now.

## Tech Stack 🛠️

*   **Frontend:** Streamlit, Custom CSS
*   **Backend:** Python
*   **Machine Learning:** scikit-learn (TfidfVectorizer, cosine_similarity)
*   **Data Manipulation:** pandas, numpy
*   **Utilities:** fuzzywuzzy, python-Levenshtein, requests

## Installation & Setup 🚀

1.  **Clone the repository:**
    ```bash
    git clone <your-repo-url>
    cd Movie_Recommendation_System
    ```

2.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

3.  **Download the dataset (or generate a mock dataset):**
    ```bash
    python download_data.py
    ```

4.  **Train the recommendation model:**
    This script processes the data, computes similarity matrices, and saves them as pickle files in `app/data/`.
    ```bash
    python app/train_model.py
    ```

5.  **Configure OMDB API Key (Optional but recommended):**
    To get real movie posters, set your OMDB API key as an environment variable:
    ```bash
    # Windows
    set OMDB_API_KEY=your_api_key_here
    
    # macOS/Linux
    export OMDB_API_KEY="your_api_key_here"
    ```
    *If no API key is set, the app will gracefully fall back to placeholder images and mock trending data.*

6.  **Run the application:**
    ```bash
    streamlit run app/main.py
    ```

## Project Structure 📁

```text
Movie_Recommendation_System/
│
├── app/
│   ├── main.py            # Streamlit frontend application
│   ├── recommender.py     # Core recommendation logic & fuzzy search
│   ├── train_model.py     # Data processing and model training script
│   ├── utils.py           # OMDB API interactions and mock fallbacks
│   │
│   └── data/              # Stores movies.pkl and similarity.pkl
│
├── assets/                
│   └── screenshots/       # Store project screenshots here
│
├── notebooks/             # Jupyter notebooks for EDA and experimentation
├── download_data.py       # Script to fetch a public movie dataset
├── requirements.txt       # Python dependencies
├── .gitignore             
└── README.md              # Project documentation
```

## Deployment 🌐

This project is fully ready for deployment on **Streamlit Community Cloud** or **Hugging Face Spaces**. 
Ensure that `app/data/movies.pkl` and `app/data/similarity.pkl` are generated before deployment or run the training script during the build process.

## Screenshots 📸
<img width="1527" height="630" alt="image" src="https://github.com/user-attachments/assets/94dee7f5-3928-4a9d-83cb-83a1ef16c5b8" />

<img width="1532" height="627" alt="image" src="https://github.com/user-attachments/assets/09e687f1-9a6e-4633-a3a2-cdba8e7cc39b" />

<img width="1536" height="632" alt="image" src="https://github.com/user-attachments/assets/b1628368-f9d8-4a4c-97ac-f939979e73a6" />


## Future Improvements 🚀
- Watchlist and Favorites functionality.
- Mood-based recommendation logic.
- Integration with user authentication.
