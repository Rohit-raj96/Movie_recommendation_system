import streamlit as st
import pickle
import pandas as pd

# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="🎬 Movie Recommender",
    page_icon="🎬",
    layout="wide",
)

# ── Custom CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Bebas+Neue&family=DM+Sans:wght@300;400;500&display=swap');

/* Background */
.stApp {
    background: #0d0d0d;
    color: #f0ede8;
}

/* Hide Streamlit branding */
#MainMenu, footer, header { visibility: hidden; }

/* Title */
.main-title {
    font-family: 'Bebas Neue', cursive;
    font-size: 5rem;
    letter-spacing: 0.1em;
    color: #f0ede8;
    line-height: 1;
    margin-bottom: 0;
}
.main-subtitle {
    font-family: 'DM Sans', sans-serif;
    font-size: 1rem;
    color: #888;
    letter-spacing: 0.3em;
    text-transform: uppercase;
    margin-bottom: 2.5rem;
}

/* Select box label */
.stSelectbox label {
    font-family: 'DM Sans', sans-serif;
    color: #aaa;
    font-size: 0.85rem;
    letter-spacing: 0.2em;
    text-transform: uppercase;
}

/* Select box itself */
.stSelectbox > div > div {
    background: #1a1a1a !important;
    border: 1px solid #333 !important;
    border-radius: 4px !important;
    color: #f0ede8 !important;
    font-family: 'DM Sans', sans-serif !important;
}

/* Button */
.stButton > button {
    background: #e8c547;
    color: #0d0d0d;
    font-family: 'Bebas Neue', cursive;
    font-size: 1.2rem;
    letter-spacing: 0.15em;
    border: none;
    border-radius: 3px;
    padding: 0.6rem 2.5rem;
    transition: all 0.2s;
    width: 100%;
}
.stButton > button:hover {
    background: #f5d55a;
    transform: translateY(-1px);
}

/* Movie card */
.movie-card {
    background: #1a1a1a;
    border: 1px solid #2a2a2a;
    border-radius: 6px;
    padding: 1.5rem 1.2rem;
    text-align: center;
    transition: border-color 0.2s, transform 0.2s;
    height: 100%;
}
.movie-card:hover {
    border-color: #e8c547;
    transform: translateY(-3px);
}
.movie-number {
    font-family: 'Bebas Neue', cursive;
    font-size: 2.5rem;
    color: #e8c547;
    line-height: 1;
}
.movie-name {
    font-family: 'DM Sans', sans-serif;
    font-size: 1rem;
    font-weight: 500;
    color: #f0ede8;
    margin-top: 0.4rem;
    line-height: 1.3;
}
.divider {
    border: none;
    border-top: 1px solid #222;
    margin: 2rem 0;
}
</style>
""", unsafe_allow_html=True)

# ── Load data ─────────────────────────────────────────────────────────────────
@st.cache_resource
def load_data():
    movies = pickle.load(open('movies.pkl', 'rb'))
    similarity = pickle.load(open('similarity.pkl', 'rb'))
    return movies, similarity

try:
    movies_df, similarity = load_data()
except FileNotFoundError:
    st.error("⚠️ **movies.pkl** or **similarity.pkl** not found! Run model_saver.py in Colab first and place both files in this folder.")
    st.stop()

# ── Recommend function ────────────────────────────────────────────────────────
def recommend(movie):
    idx = movies_df[movies_df['title'] == movie].index[0]
    distances = similarity[idx]
    movies_list = sorted(
        list(enumerate(distances)), reverse=True, key=lambda x: x[1]
    )[1:6]
    return [movies_df.iloc[i[0]].title for i in movies_list]

# ── UI ────────────────────────────────────────────────────────────────────────
st.markdown('<div class="main-title">MOVIE<br>FINDER</div>', unsafe_allow_html=True)
st.markdown('<div class="main-subtitle">Content-Based Recommendation Engine</div>', unsafe_allow_html=True)

col1, col2 = st.columns([3, 1])
with col1:
    selected_movie = st.selectbox(
        "Choose a movie",
        sorted(movies_df['title'].values),
        index=None,
        placeholder="Type a movie title..."
    )
with col2:
    st.write("")
    st.write("")
    recommend_btn = st.button("RECOMMEND →")

# ── Results ───────────────────────────────────────────────────────────────────
if recommend_btn:
    if selected_movie:
        recs = recommend(selected_movie)
        st.markdown('<hr class="divider">', unsafe_allow_html=True)
        st.markdown(f'<p style="font-family:\'DM Sans\',sans-serif; color:#888; letter-spacing:0.2em; text-transform:uppercase; font-size:0.8rem;">Similar to <span style="color:#e8c547">{selected_movie}</span></p>', unsafe_allow_html=True)

        cols = st.columns(5)
        for i, (col, movie) in enumerate(zip(cols, recs)):
            with col:
                st.markdown(f"""
                <div class="movie-card">
                    <div class="movie-number">0{i+1}</div>
                    <div class="movie-name">{movie}</div>
                </div>
                """, unsafe_allow_html=True)
    else:
        st.warning("Please select a movie first!")
