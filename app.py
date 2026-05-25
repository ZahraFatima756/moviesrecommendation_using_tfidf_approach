import streamlit as st
import pandas as pd
import requests
import pickle

# ============================================================================
# 1. PAGE CONFIGURATION & THEME
# ============================================================================
st.set_page_config(
    page_title="Cinematique | Movie Recommender",
    page_icon="🎬",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Custom CSS for a Premium, Cinematic Dark Mode
st.markdown("""
    <style>
    /* Main viewport customization */
    .main {
        background-color: #0e1117;
        font-family: 'Helvetica Neue', Helvetica, Arial, sans-serif;
    }
    
    /* Hero Title styling */
    .hero-title {
        font-size: 3rem !important;
        font-weight: 800 !important;
        background: linear-gradient(45deg, #ff4b4b, #ff7676);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0.2rem;
    }
    .hero-subtitle {
        color: #808495;
        font-size: 1.1rem;
        margin-bottom: 2.5rem;
    }
    
    /* Clean, modern Movie Card Layout */
    .movie-card {
        background-color: #1e222b;
        border-radius: 12px;
        padding: 12px;
        text-align: center;
        transition: transform 0.3s ease, box-shadow 0.3s ease;
        box-shadow: 0 4px 15px rgba(0,0,0,0.4);
        margin-bottom: 20px;
    }
    .movie-card:hover {
        transform: translateY(-6px);
        box-shadow: 0 10px 25px rgba(255, 4b, 4b, 0.25);
    }
    
    /* Movie Title Labels below posters */
    .movie-title {
        color: #ffffff !important;
        font-size: 1.05rem !important;
        font-weight: 600 !important;
        margin-top: 12px !important;
        margin-bottom: 4px !important;
        overflow: hidden;
        text-overflow: ellipsis;
        white-space: nowrap;
    }
    
    /* Streamlit Selectbox Interface override */
    div[data-baseweb="select"] {
        background-color: #1e222b !important;
        border-radius: 8px;
    }
    
    /* Streamlit Primary Button override */
    div[data-testid="stButton"] button {
        background-color: #ff4b4b !important;
        color: white !important;
        border: none !important;
        padding: 0.6rem 2rem !important;
        border-radius: 8px !important;
        font-weight: 600 !important;
        font-size: 1rem !important;
        transition: background-color 0.2s ease;
    }
    div[data-testid="stButton"] button:hover {
        background-color: #e03e3e !important;
        color: white !important;
    }
    </style>
""", unsafe_allow_html=True)

# ============================================================================
# 2. HELPER FUNCTIONS & DATA LOADER
# ============================================================================
@st.cache_data
def load_model_data():
    """Safely loads serialized data components from the models directory."""
    # Adjust paths if your file names differ slightly
    movies = pickle.load(open('models/movies_list.pkl', 'rb'))
    tfidf_matrix = pickle.load(open('models/tfidf_matrix.pkl', 'rb'))
    return movies, tfidf_matrix

def fetch_poster(movie_id):
    """
    Fetches the live poster path from the TMDb API using the movie's unique ID.
    Falls back to a clean placeholder image if the API call fails.
    """
    fallback_image = "https://images.unsplash.com/photo-1536440136628-849c177e76a1?w=400&q=80"
    
    # Replace 'YOUR_TMDB_API_KEY_HERE' with your real TMDb v3 API key string
    api_key = "8265bd1679663a7ea12ac168da84d2e8" 
    url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key={api_key}&language=en-US"
    
    try:
        response = requests.get(url, timeout=5)
        if response.status_code == 200:
            data = response.json()
            poster_path = data.get('poster_path')
            if poster_path:
                return f"https://image.tmdb.org/t/p/w500{poster_path}"
    except Exception:
        pass # Fail silently and return the fallback image layout below
        
    return fallback_image

def get_recommendations(movie_title, movies_df, tfidf_matrix):

    

    from sklearn.metrics.pairwise import cosine_similarity
    
    idx = movies_df[movies_df['title'] == movie_title].index[0]
    sim_scores = list(enumerate(cosine_similarity(tfidf_matrix[idx], tfidf_matrix).flatten()))
    sim_scores = sorted(sim_scores, key=lambda x: x[1], reverse=True)[1:6]
    
    recommended_movies = []
    for i in sim_scores:
        movie_row = movies_df.iloc[i[0]]
        recommended_movies.append({
            'title': movie_row['title'],
            'id': movie_row.get('movie_id', movie_row.get('id')) # fallback key support
        })
    return recommended_movies

# Initialize and parse the data assets
try:
    movies, tfidf_matrix = load_model_data()
    movie_list = movies['title'].values
except Exception as e:
    st.error(f"Error loading backend pkl models. Verify files are in 'models/': {e}")
    movie_list = ["Error Loading Movies"]

# ============================================================================
# 3. INTERFACE HEADER
# ============================================================================
st.markdown('<h1 class="hero-title">🎬 Cinematique</h1>', unsafe_allow_html=True)
st.markdown('<p class="hero-subtitle">Discover your next favorite film using content-based filtering algorithm architecture.</p>', unsafe_allow_html=True)

# ============================================================================
# 4. ACTION CONTROLS ROW
# ============================================================================
col_search, col_btn = st.columns([4, 1])

with col_search:
    selected_movie = st.selectbox(
        "Enter the name of your favorite English movie",
        movie_list,
        label_visibility="collapsed" # Hides the redundant native input field text
    )

with col_btn:
    st.write("#") # Visual spacing element to align vertically with the selector box
    button_clicked = st.button("Get Recommendations", use_container_width=True)

st.markdown("---")

# ============================================================================
# 5. RECOMMENDATIONS DISPLAY GRID
# ============================================================================
if button_clicked and "movies" in locals():
    with st.spinner("Analyzing structural textual similarities..."):
        try:
            recommendations = get_recommendations(selected_movie, movies, tfidf_matrix)
            
            st.markdown("### 🍿 Handpicked for You")
            cols = st.columns(5) # Create 5 columns across the responsive viewport grid
            
            for index, col in enumerate(cols):
                if index < len(recommendations):
                    movie_title = recommendations[index]['title']
                    movie_id = recommendations[index]['id']
                    
                    # Live async retrieval of the image path string
                    poster_url = fetch_poster(movie_id)
                    
                    with col:
                        st.markdown(f"""
                            <div class="movie-card">
                                <img src="{poster_url}" 
                                     style="width:100%; height:320px; border-radius:8px; object-fit: cover;"
                                     onerror="this.onerror=null; this.src='https://images.unsplash.com/photo-1536440136628-849c177e76a1?w=400&q=80';">
                                <p class="movie-title" title="{movie_title}">{movie_title}</p>
                            </div>
                        """, unsafe_allow_html=True)
        except Exception as err:
            st.error(f"An unexpected error occurred during prediction: {err}")
            