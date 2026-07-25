import pandas as pd
import requests
import os

DATA_DIR = "app/data"
CSV_PATH = os.path.join(DATA_DIR, "movies.csv")

def download_or_generate_data():
    os.makedirs(DATA_DIR, exist_ok=True)
    
    # Try to download a known public movie dataset CSV
    url = "https://raw.githubusercontent.com/rashida048/Some-NLP-Projects/master/movie_dataset.csv"
    print(f"Attempting to download dataset from {url}...")
    
    try:
        response = requests.get(url, timeout=30)
        response.raise_for_status()
        with open(CSV_PATH, 'wb') as f:
            f.write(response.content)
        print("Dataset downloaded successfully!")
        
        # We need to verify if the columns we need are present.
        # This dataset usually has: index, title, genres, keywords, cast, crew, overview, vote_average, popularity, release_date
        df = pd.read_csv(CSV_PATH)
        print(f"Loaded {len(df)} movies.")
        return
        
    except Exception as e:
        print(f"Failed to download dataset: {e}")
        print("Generating a fallback mock dataset for demonstration purposes...")
        generate_mock_dataset()

def generate_mock_dataset():
    # A small mock dataset if the download fails
    data = {
        "id": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
        "title": [
            "The Avengers", "The Dark Knight", "Inception", "Interstellar", 
            "The Matrix", "Avatar", "Gladiator", "Titanic", 
            "Jurassic Park", "The Lord of the Rings: The Fellowship of the Ring"
        ],
        "genres": [
            "Action Science Fiction Adventure", "Drama Action Crime Thriller", "Action Thriller Science Fiction Mystery Adventure", "Adventure Drama Science Fiction",
            "Action Science Fiction", "Action Adventure Fantasy Science Fiction", "Action Drama Adventure", "Drama Romance Thriller",
            "Adventure Science Fiction", "Adventure Fantasy Action"
        ],
        "keywords": [
            "marvel superhero alien invasion", "dc comics superhero batman joker", "dream mind dream world subconscious", "space travel black hole wormhole",
            "virtual reality simulated reality artificial intelligence", "alien planet 3d blue aliens", "roman empire gladiator revenge", "shipwreck iceberg romance",
            "dinosaur theme park cloning", "magic ring elves orcs hobbits"
        ],
        "cast": [
            "Robert Downey Jr. Chris Evans Mark Ruffalo", "Christian Bale Heath Ledger Aaron Eckhart", "Leonardo DiCaprio Joseph Gordon-Levitt Elliot Page", "Matthew McConaughey Anne Hathaway Jessica Chastain",
            "Keanu Reeves Laurence Fishburne Carrie-Anne Moss", "Sam Worthington Zoe Saldana Sigourney Weaver", "Russell Crowe Joaquin Phoenix Connie Nielsen", "Leonardo DiCaprio Kate Winslet Billy Zane",
            "Sam Neill Laura Dern Jeff Goldblum", "Elijah Wood Ian McKellen Orlando Bloom"
        ],
        "crew": [
            "Joss Whedon", "Christopher Nolan", "Christopher Nolan", "Christopher Nolan",
            "Lilly Wachowski Lana Wachowski", "James Cameron", "Ridley Scott", "James Cameron",
            "Steven Spielberg", "Peter Jackson"
        ],
        "overview": [
            "When an unexpected enemy emerges and threatens global safety and security, Nick Fury...",
            "Batman raises the stakes in his war on crime...",
            "Cobb, a skilled thief who commits corporate espionage by infiltrating the subconscious...",
            "The adventures of a group of explorers who make use of a newly discovered wormhole...",
            "Set in the 22nd century, The Matrix tells the story of a computer hacker...",
            "In the 22nd century, a paraplegic Marine is dispatched to the moon Pandora...",
            "In the year 180, the death of emperor Marcus Aurelius throws the Roman Empire into chaos...",
            "101-year-old Rose DeWitt Bukater tells the story of her life aboard the Titanic...",
            "A wealthy entrepreneur secretly creates a theme park featuring living dinosaurs...",
            "Young hobbit Frodo Baggins, after inheriting a mysterious ring from his uncle Bilbo, must leave his home..."
        ],
        "vote_average": [7.4, 8.4, 8.3, 8.1, 7.9, 7.2, 8.1, 7.5, 7.9, 8.0],
        "popularity": [144.44, 187.32, 167.58, 724.24, 104.30, 150.43, 95.91, 100.02, 40.41, 138.04],
        "release_date": [
            "2012-04-25", "2008-07-16", "2010-07-15", "2014-11-05",
            "1999-03-30", "2009-12-10", "2000-05-01", "1997-11-18",
            "1993-06-11", "2001-12-18"
        ]
    }
    df = pd.DataFrame(data)
    df.to_csv(CSV_PATH, index=False)
    print(f"Mock dataset saved to {CSV_PATH}")

if __name__ == "__main__":
    download_or_generate_data()
