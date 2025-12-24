import streamlit as st
import pickle
import pandas as pd


def recommened(movie):
    movie_index = movies[movies['title'] == movie].index[0]
    distances = similarity[movie_index]
    movies_list = sorted(list(enumerate(distances)), reverse=True, key=lambda x: x[1])[1:6]
    recommened_movies = []
    for i in movies_list:
        movie_id=i[0]
        # fetch poster from Api
        recommened_movies.append(movies.iloc[i[0]].title)
    return recommened_movies


movie_dict=pickle.load(open('movies_dict.pkl','rb'))
similarity=pickle.load(open('similarity.pkl','rb'))
movies=pd.DataFrame(movie_dict)

st.title("Movie Recommendation System")

select_movies_name=st.selectbox('How would like to be contaced?',(movies['title'].values))

if st.button("Recommend"):
    recoendations=recommened(select_movies_name)
    for i in recoendations:
        st.write(i)
