import streamlit as st
from scraper import scrape_books_from_openlibrary
from recommender import create_similarity_matrix, recommend_books

st.title("📚 AI Book Recommender System")

subject = st.selectbox(
    "Choose a genre:",
    ["science_fiction", "fantasy", "romance", "history", "mystery"]
)

limit = st.slider("Number of books to load:", 5, 50, 20)

st.write("Fetching books...")
df = scrape_books_from_openlibrary(subject, limit)

if df.empty:
    st.error("No books found. Try a different subject.")
    st.stop()

sim_matrix = create_similarity_matrix(df)

book = st.selectbox("Select a book:", df["title"].tolist())

if st.button("Recommend"):
    st.write("### Recommended Books:")
    recs = recommend_books(book, df, sim_matrix)
    for r in recs:
        st.write("- ", r)
