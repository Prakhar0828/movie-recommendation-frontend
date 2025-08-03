"""
Movie Recommendation System - Streamlit Frontend
Simple and clean interface for movie recommendations.
"""

import streamlit as st
import random
from datetime import datetime

# Page configuration
st.set_page_config(
    page_title="Movie Recommendation System",
    page_icon="🎬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Sample movie data (will be replaced with API calls later)
SAMPLE_MOVIES = [
    {
        "id": 1,
        "title": "The Shawshank Redemption",
        "year": 1994,
        "description": "Two imprisoned men bond over a number of years, finding solace and eventual redemption through acts of common decency.",
        "rating": 9.3,
        "genres": ["Drama", "Crime"]
    },
    {
        "id": 2,
        "title": "The Godfather",
        "year": 1972,
        "description": "The aging patriarch of an organized crime dynasty transfers control of his clandestine empire to his reluctant son.",
        "rating": 9.2,
        "genres": ["Crime", "Drama"]
    },
    {
        "id": 3,
        "title": "The Dark Knight",
        "year": 2008,
        "description": "When the menace known as the Joker wreaks havoc and chaos on the people of Gotham, Batman must accept one of the greatest psychological and physical tests of his ability to fight injustice.",
        "rating": 9.0,
        "genres": ["Action", "Crime", "Drama"]
    },
    {
        "id": 4,
        "title": "Inception",
        "year": 2010,
        "description": "A thief who steals corporate secrets through the use of dream-sharing technology is given the inverse task of planting an idea into the mind of a C.E.O.",
        "rating": 8.8,
        "genres": ["Action", "Adventure", "Sci-Fi"]
    },
    {
        "id": 5,
        "title": "The Matrix",
        "year": 1999,
        "description": "A computer programmer discovers that reality as he knows it is a simulation created by machines, and joins a rebellion to break free.",
        "rating": 8.7,
        "genres": ["Action", "Sci-Fi"]
    },
    {
        "id": 6,
        "title": "Interstellar",
        "year": 2014,
        "description": "A team of explorers travel through a wormhole in space in an attempt to ensure humanity's survival.",
        "rating": 8.6,
        "genres": ["Adventure", "Drama", "Sci-Fi"]
    },
    {
        "id": 7,
        "title": "Pulp Fiction",
        "year": 1994,
        "description": "The lives of two mob hitmen, a boxer, a gangster and his wife, and a pair of diner bandits intertwine in four tales of violence and redemption.",
        "rating": 8.9,
        "genres": ["Crime", "Drama"]
    },
    {
        "id": 8,
        "title": "Fight Club",
        "year": 1999,
        "description": "An insomniac office worker and a devil-may-care soapmaker form an underground fight club that evolves into something much, much more.",
        "rating": 8.8,
        "genres": ["Drama"]
    },
    {
        "id": 9,
        "title": "Goodfellas",
        "year": 1990,
        "description": "The story of Henry Hill and his life in the mob, covering his relationship with his wife Karen Hill and his mob partners Jimmy Conway and Tommy DeVito.",
        "rating": 8.7,
        "genres": ["Biography", "Crime", "Drama"]
    },
    {
        "id": 10,
        "title": "The Silence of the Lambs",
        "year": 1991,
        "description": "A young F.B.I. cadet must receive the help of an incarcerated and manipulative cannibal killer to help catch another serial killer, a madman who skins his victims.",
        "rating": 8.6,
        "genres": ["Crime", "Drama", "Thriller"]
    }
]

# Available genres
AVAILABLE_GENRES = [
    "Action", "Adventure", "Animation", "Biography", "Comedy", "Crime", 
    "Drama", "Family", "Fantasy", "History", "Horror", "Musical", 
    "Mystery", "Romance", "Sci-Fi", "Sport", "Thriller", "War", "Western"
]

def display_header():
    """Display the main header of the application."""
    st.markdown("""
    <h1 style='text-align: center; color: #1f77b4; margin-bottom: 2rem;'>
        🎬 Movie Recommendation System
    </h1>
    <p style='text-align: center; font-size: 1.2rem; color: #7f8c8d; margin-bottom: 3rem;'>
        Discover your next favorite movie with intelligent genre-based recommendations
    </p>
    """, unsafe_allow_html=True)

def display_stats():
    """Display statistics about the movie database."""
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Movies Available", len(SAMPLE_MOVIES))
    
    with col2:
        st.metric("Genres", len(AVAILABLE_GENRES))
    
    with col3:
        avg_rating = sum(movie["rating"] for movie in SAMPLE_MOVIES) / len(SAMPLE_MOVIES)
        st.metric("Avg Rating", f"{avg_rating:.1f}")
    
    with col4:
        st.metric("Latest Year", datetime.now().year)

def display_movie_card(movie):
    """Display a single movie card."""
    with st.container():
        st.markdown(f"""
        <div style="
            background: white;
            border-radius: 10px;
            padding: 1.5rem;
            margin: 1rem 0;
            box-shadow: 0 4px 6px rgba(0,0,0,0.1);
            border-left: 4px solid #1f77b4;
        ">
            <h3 style="color: #2c3e50; margin-bottom: 0.5rem;">{movie['title']}</h3>
            <p style="color: #7f8c8d; margin-bottom: 0.5rem;">({movie['year']})</p>
            <p style="color: #f39c12; font-weight: bold; margin-bottom: 0.5rem;">⭐ {movie['rating']}/10</p>
            <div style="margin-bottom: 0.5rem;">
                {''.join([f'<span style="background: #ecf0f1; padding: 0.3rem 0.6rem; border-radius: 15px; font-size: 0.8rem; color: #34495e; margin-right: 0.5rem;">{genre}</span>' for genre in movie['genres']])}
            </div>
            <p style="color: #555; line-height: 1.5;">{movie['description']}</p>
        </div>
        """, unsafe_allow_html=True)

def get_recommendations_page():
    """Main recommendations page."""
    st.markdown("## 🎯 Get Personalized Recommendations")
    
    # Genre selection
    st.markdown("### Select Your Favorite Genres")
    
    # Create columns for genre selection
    col1, col2, col3 = st.columns(3)
    
    selected_genres = []
    
    with col1:
        for i in range(0, len(AVAILABLE_GENRES), 3):
            if i < len(AVAILABLE_GENRES):
                genre = AVAILABLE_GENRES[i]
                if st.checkbox(genre, key=f"genre_{i}"):
                    selected_genres.append(genre)
    
    with col2:
        for i in range(1, len(AVAILABLE_GENRES), 3):
            if i < len(AVAILABLE_GENRES):
                genre = AVAILABLE_GENRES[i]
                if st.checkbox(genre, key=f"genre_{i}"):
                    selected_genres.append(genre)
    
    with col3:
        for i in range(2, len(AVAILABLE_GENRES), 3):
            if i < len(AVAILABLE_GENRES):
                genre = AVAILABLE_GENRES[i]
                if st.checkbox(genre, key=f"genre_{i}"):
                    selected_genres.append(genre)
    
    # Number of recommendations
    num_recommendations = st.slider("Number of recommendations", 1, 20, 10)
    
    # Buttons
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        if st.button("🎬 Get Recommendations", use_container_width=True):
            if selected_genres:
                # Simulate getting recommendations
                recommendations = get_sample_recommendations(selected_genres, num_recommendations)
                display_recommendations(recommendations, selected_genres)
            else:
                st.warning("Please select at least one genre to get recommendations.")
        
        if st.button("🎲 Surprise Me!", use_container_width=True):
            recommendations = get_random_recommendations(num_recommendations)
            display_recommendations(recommendations, [])

def get_sample_recommendations(selected_genres, count):
    """Get sample recommendations based on selected genres."""
    # Filter movies by selected genres
    filtered_movies = []
    for movie in SAMPLE_MOVIES:
        if any(genre in movie["genres"] for genre in selected_genres):
            filtered_movies.append(movie)
    
    # If not enough movies, add some random ones
    if len(filtered_movies) < count:
        remaining_movies = [m for m in SAMPLE_MOVIES if m not in filtered_movies]
        filtered_movies.extend(random.sample(remaining_movies, min(count - len(filtered_movies), len(remaining_movies))))
    
    return random.sample(filtered_movies, min(count, len(filtered_movies)))

def get_random_recommendations(count):
    """Get random recommendations."""
    return random.sample(SAMPLE_MOVIES, min(count, len(SAMPLE_MOVIES)))

def display_recommendations(recommendations, selected_genres):
    """Display the recommendations."""
    st.markdown("## 🎬 Your Recommendations")
    
    if selected_genres:
        st.markdown(f"**Based on your selection:** {', '.join(selected_genres)}")
    else:
        st.markdown("**Here are some random picks for you!**")
    
    # Display recommendations
    for i, movie in enumerate(recommendations, 1):
        col1, col2 = st.columns([1, 20])
        with col1:
            st.markdown(f"**#{i}**")
        with col2:
            display_movie_card(movie)
    
    # Refresh button
    if st.button("🔄 Get New Recommendations", use_container_width=True):
        st.rerun()

def browse_movies_page():
    """Browse all movies page."""
    st.markdown("## 📚 Browse All Movies")
    
    # Search functionality
    search_term = st.text_input("🔍 Search movies by title:", placeholder="Enter movie title...")
    
    # Filter by genre
    filter_genre = st.selectbox("🎭 Filter by genre:", ["All Genres"] + AVAILABLE_GENRES)
    
    # Filter movies
    filtered_movies = SAMPLE_MOVIES.copy()
    
    if search_term:
        filtered_movies = [m for m in filtered_movies if search_term.lower() in m["title"].lower()]
    
    if filter_genre != "All Genres":
        filtered_movies = [m for m in filtered_movies if filter_genre in m["genres"]]
    
    # Display results
    if filtered_movies:
        st.markdown(f"**Found {len(filtered_movies)} movie(s)**")
        
        for movie in filtered_movies:
            display_movie_card(movie)
    else:
        st.info("No movies found matching your criteria.")

def about_page():
    """About page."""
    st.markdown("## ℹ️ About")
    
    st.markdown("""
    ### 🎬 Movie Recommendation System
    
    This application helps you discover new movies based on your genre preferences. 
    Our intelligent recommendation engine analyzes your selections and suggests movies that match your taste.
    
    #### ✨ Features:
    - **Genre-based Recommendations**: Get personalized movie suggestions based on your favorite genres
    - **Random Discovery**: Let our system surprise you with random picks
    - **Movie Database**: Browse through our extensive collection of movies
    - **Smart Filtering**: Search and filter movies by title and genre
    
    #### 🔧 How it works:
    1. Select your favorite genres from the available options
    2. Choose how many recommendations you want
    3. Click "Get Recommendations" to receive personalized suggestions
    4. Explore the recommended movies and discover new favorites!
    
    *Built with ❤️ using Streamlit and FastAPI*
    """)

def main():
    """Main application function."""
    display_header()
    display_stats()
    
    # Sidebar navigation
    st.sidebar.markdown("## 🧭 Navigation")
    page = st.sidebar.selectbox(
        "Choose a page:",
        ["Get Recommendations", "Browse Movies", "About"]
    )
    
    # Sidebar info
    st.sidebar.markdown("---")
    st.sidebar.markdown("### 📊 Quick Stats")
    st.sidebar.metric("Total Movies", len(SAMPLE_MOVIES))
    st.sidebar.metric("Genres Available", len(AVAILABLE_GENRES))
    st.sidebar.metric("Avg Rating", f"{sum(m['rating'] for m in SAMPLE_MOVIES) / len(SAMPLE_MOVIES):.1f}")
    
    # Page routing
    if page == "Get Recommendations":
        get_recommendations_page()
    elif page == "Browse Movies":
        browse_movies_page()
    elif page == "About":
        about_page()

if __name__ == "__main__":
    main() 