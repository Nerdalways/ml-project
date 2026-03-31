import streamlit as st
import pickle
import pandas as pd

# 1. Load the similarity matrix (Make sure the file is in your folder!)
similarity = pickle.load(open('similarity.pkl', 'rb'))

def recommend(movie):
    # 2. Changed 'new_df' to 'movies' to match the dataframe loaded below
    movie_index = movies[movies['title'] == movie].index[0]
    distances = similarity[movie_index]
    movies_list = sorted(list(enumerate(distances)), reverse=True, key=lambda x: x[1])[1:6]
    

    # 3. Create an empty list to hold the movie names instead of printing them
    recommended_movies = []
    for i in movies_list:
        movie_id = i[0]
        #fetch poster
        
        recommended_movies.append(movies.iloc[i[0]].title)
        
    return recommended_movies

# Load the movie dictionary and create the dataframe
movies_dict = pickle.load(open('movies_dict.pkl', 'rb'))
movies = pd.DataFrame(movies_dict)

st.title("Movie Recommender System")

# Dropdown to select a movie
selected_movie_name = st.selectbox(
    "Select a movie to get recommendations:", 
    movies['title'].values
)

# 4. Button logic: call the function, save the returned list, and write each name to the screen
if st.button('Recommend'):
    recommendations = recommend(selected_movie_name)
    for i in recommendations:
        st.write(i)
    