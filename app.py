import pickle
import streamlit as st
import numpy as np
import pandas as pd
from scipy.sparse import csr_matrix

st.set_page_config(
    page_title="Book Recommender System",
    page_icon="📚",
    layout="wide"
)

st.header("Book Recommender System | Collaborative Filtering")

model = pickle.load(open('Trained/Model.pkl', 'rb'))
book_names = pickle.load(open('Trained/Book_Names.pkl', 'rb'))
final_rating = pickle.load(open('Trained/Final_Rating.pkl', 'rb'))
book_pivot = pickle.load(open('Trained/Book_Pivot.pkl', 'rb'))

book_sparse = csr_matrix(book_pivot)

# -------------------- FUNCTIONS --------------------
def fetch_poster(book_titles):
    posters = []
    for title in book_titles:
        match = final_rating[final_rating['Title'] == title]
        if not match.empty and 'URL' in final_rating.columns:
            posters.append(match.iloc[0]['URL'])
        else:
            posters.append("https://via.placeholder.com/150")
    return posters


def recommend_book(book_name, n_recommendations=5):
    book_id = book_pivot.index.get_loc(book_name)

    distances, suggestions = model.kneighbors(
        book_sparse[book_id],
        n_neighbors=n_recommendations + 1
    )

    recommended_books = []
    for idx in suggestions[0][1:]:
        recommended_books.append(book_pivot.index[idx])

    poster_urls = fetch_poster(recommended_books)

    return recommended_books, poster_urls


# -------------------- UI --------------------
selected_book = st.selectbox(
    "Type or select a book from the dropdown",
    book_names
)

if st.button("Show Recommendation"):
    recommended_books, poster_urls = recommend_book(selected_book)

    cols = st.columns(5)
    for col, book, poster in zip(cols, recommended_books, poster_urls):
        with col:
            st.text(book)
            st.image(poster)
