import streamlit as st
import pandas as pd
import pickle
import requests

def fetch_poster(movie_id):
    response = requests.get(
        f"https://api.themoviedb.org/3/movie/{movie_id}?api_key=7da1c256c7f9d883c19a80983573e877&language=en-US"
    )
    data = response.json()
    return "https://image.tmdb.org/t/p/w500/" + data['poster_path']

# Netflix-style red title using HTML for full customization
st.markdown("""
<h1 style="
    color: #b1060f;
    font-family: 'Trebuchet MS', 'Arial', sans-serif;
    text-align: center;
    letter-spacing: 2px;
    font-weight: bold;
    text-shadow: 2px 2px 10px #000;
">
🍿 Movie Recommender System
</h1>
""", unsafe_allow_html=True)

# Netflix-themed custom CSS for the app
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #000000 80%, #b1060f 100%);
    background-attachment: fixed;
}
div[data-testid="stSelectbox"] label {
    color: #b1060f;
    font-weight: bold;
}
div[data-testid="stSelectbox"] {
    background: rgba(16,16,16,0.72);
    padding: 12px;
    border-radius: 10px;
    border: 2px solid #b1060f;
}
div[data-testid="column"] {
    background: #181818;
    padding: 10px;
    border-radius: 15px;
    box-shadow: 0 0 12px #b1060f;
    border: 2px solid #b1060f;
}
.stCaption {
    color: #b1060f !important;
    font-weight: bold;
    font-size: 16px;
    text-align: center;
}
.stButton>button {
    background-color: #b1060f;
    color: #fff;
    font-weight: bold;
    border-radius: 8px;
    border: none;
}
.stButton>button:hover {
    background-color: #db1717;
    color: #fff;
}
</style>
""", unsafe_allow_html=True)

movies_df = pickle.load(open("movies.pkl", 'rb'))
similarity = pickle.load(open("similarity.pkl", 'rb'))

def recommend(movie):
    movie_index = movies_df[movies_df['title'] == movie].index[0]
    distances = similarity[movie_index]
    movies_list = sorted(list(enumerate(distances)), key=lambda x: x[1], reverse=True)[1:6]

    recommended_movies = []
    recommended_posters = []

    for i in movies_list:
        movie_id = movies_df.iloc[i[0]].movie_id
        recommended_movies.append(movies_df.iloc[i[0]].title)
        recommended_posters.append(fetch_poster(movie_id))

    return recommended_movies, recommended_posters

movie_titles = movies_df['title'].values

selected_movie_name = st.selectbox("🎬 Select a movie to get similar picks:", movie_titles)

if st.button("Show Recommendations"):
    names, posters = recommend(selected_movie_name)
    cols = st.columns(5)

    for i, col in enumerate(cols):
        with col:
            st.image(posters[i])
            st.markdown(f'<p class="stCaption">{names[i]}</p>', unsafe_allow_html=True)
