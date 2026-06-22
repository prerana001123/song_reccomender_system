# import streamlit as st
#
# import pandas as pd
# from sklearn.preprocessing import StandardScaler
# from sklearn.metrics.pairwise import cosine_similarity
#
# st.set_page_config(page_title="Song Recommender")
#
# @st.cache_data
# def load_data():
#     df = pd.read_csv("SingerAndSongs.csv")
#     df = df.dropna(subset=['Song name'])
#     df = df.reset_index(drop=True)
#     return df
#
# df = load_data()
#
# # feature columns
# feature_cols = [
#     'danceability', 'energy', 'acousticness',
#     'instrumentalness', 'liveness', 'speechiness',
#     'tempo', 'loudness', 'valence'
# ]
#
# # scaling
# scaler = StandardScaler()
# scaled_features = scaler.fit_transform(df[feature_cols])
# scaled_df = pd.DataFrame(scaled_features, columns=feature_cols)
#
# # cosine similarity
# cosine_sim = cosine_similarity(scaled_df)
#
# # recommender function
# def recommend_songs(song_name, top_n=5):
#     idx = df[df['Song name'] == song_name].index[0]
#     sim_scores = list(enumerate(cosine_sim[idx]))
#     sim_scores = sorted(sim_scores, key=lambda x: x[1], reverse=True)
#     sim_scores = sim_scores[1: top_n + 1]
#     song_indices = [i[0] for i in sim_scores]
#     return df.iloc[song_indices][['Song name', 'Singer', 'track_href']]
#
# # ---------- UI ----------
# st.title("🎵 Song Recommendation System")
#
# selected_song = st.selectbox(
#     "🎧 Select a song:",
#     sorted(df['Song name'].unique())
# )
#
#
#
#
#
# def extract_track_id(track_href):
#     return track_href.split("/")[-1]
# def get_album_image(track_id):
#     return f"https://i.scdn.co/image/{track_id}"
# def get_album_image_from_href(track_href):
#     track_id = track_href.split("/")[-1]
#     return f"https://i.scdn.co/image/{track_id}"
#
# if st.button("🔍 Recommend"):
#     recs = recommend_songs(selected_song)
#
#     st.subheader("✨ Recommended Songs")
#
#     for _, row in recs.iterrows():
#         img_url = get_album_image_from_href(row['track_href'])
#         st.image(img_url, width=150)
#         st.write(f"🎵 **{row['Song name']}** — {row['Singer']}")
#
# # st.title("Song Recommender System")
# # selected_movie = st.selectbox(
# #     "Type or select a movie from the dropdown",
# #     ("email",
# #      "phone")
# # )
# # st.set_page_config(page_title="Song Recommender", layout="centered")
# #
# # st.title("🎵 Song Recommendation System")
# # st.write(
# #     "Select a song you like and get recommendations based on audio similarity "
# #     "(danceability, energy, mood, tempo, etc.)."
# # )
# # selected_song = st.selectbox(
# #     "🎧 Choose a song:",
# #     sorted(df['Song name'].unique())
# # )
#
# import streamlit as st
# import pandas as pd
# import requests
# from sklearn.preprocessing import StandardScaler
# from sklearn.metrics.pairwise import cosine_similarity
#
# # --------------------------------------------------
# # Page config
# # --------------------------------------------------
# st.set_page_config(page_title="Song Recommendation System", layout="centered")
#
# # --------------------------------------------------
# # Load data
# # --------------------------------------------------
# @st.cache_data
# def load_data():
#     df = pd.read_csv("SingerAndSongs.csv")
#     df = df.dropna(subset=['Song name'])
#     df = df.reset_index(drop=True)
#     return df
#
# df = load_data()
#
# # --------------------------------------------------
# # Feature columns
# # --------------------------------------------------
# feature_cols = [
#     'danceability',
#     'energy',
#     'acousticness',
#     'instrumentalness',
#     'liveness',
#     'speechiness',
#     'tempo',
#     'loudness',
#     'valence'
# ]
#
# # --------------------------------------------------
# # Scale features
# # --------------------------------------------------
# scaler = StandardScaler()
# scaled_features = scaler.fit_transform(df[feature_cols])
# scaled_df = pd.DataFrame(scaled_features, columns=feature_cols)
#
# # --------------------------------------------------
# # Cosine similarity
# # --------------------------------------------------
# cosine_sim = cosine_similarity(scaled_df)
#
# # --------------------------------------------------
# # Recommendation function
# # --------------------------------------------------
# def recommend_songs(song_name, top_n=5):
#     idx = df[df['Song name'] == song_name].index[0]
#     sim_scores = list(enumerate(cosine_sim[idx]))
#     sim_scores = sorted(sim_scores, key=lambda x: x[1], reverse=True)
#     sim_scores = sim_scores[1: top_n + 1]
#     song_indices = [i[0] for i in sim_scores]
#     return df.iloc[song_indices][['Song name', 'Singer']]
#
# # --------------------------------------------------
# # iTunes API function for posters (NO LOGIN REQUIRED)
# # --------------------------------------------------
# def get_itunes_image(song, artist):
#     query = f"{song} {artist}".replace(" ", "+")
#     url = f"https://itunes.apple.com/search?term={query}&limit=1"
#
#     try:
#         response = requests.get(url).json()
#         if response["resultCount"] > 0:
#             return response["results"][0]["artworkUrl100"].replace("100x100", "300x300")
#     except:
#         pass
#
#     return None
#
# # --------------------------------------------------
# # UI
# # --------------------------------------------------
# st.title("🎵 Song Recommendation System")
# st.write(
#     "Select a song you like and get recommendations based on audio similarity "
#     "(danceability, energy, mood, tempo, etc.)."
# )
#
# selected_song = st.selectbox(
#     "🎧 Choose a song:",
#     sorted(df['Song name'].unique())
# )
#
# mood = st.radio(
#     "😊 Choose your mood:",
#     ["Any", "Happy", "Sad", "Party", "Chill"],
#     horizontal=True
# )


# if st.button("🔍 Recommend"):
#     recs = recommend_songs(selected_song).reset_index(drop=True)
#
#     st.subheader("✨ Recommended Songs")
#
#     for _, row in recs.iterrows():
#         img_url = get_itunes_image(row['Song name'], row['Singer'])
#
#         if img_url:
#             st.image(img_url, width=160)
#
#         st.write(f"🎵 **{row['Song name']}** — {row['Singer']}")
#         st.markdown("---")
#
# if st.button("🔍 Recommend"):
#     recs = recommend_songs(selected_song, top_n=20).reset_index(drop=True)
#
#     # apply mood filter
#     if mood != "Any":
#         if mood == "Happy":
#             recs = recs[scaled_df.loc[recs.index, 'valence'] > 0]
#
#         elif mood == "Sad":
#             recs = recs[scaled_df.loc[recs.index, 'valence'] < 0]
#
#         elif mood == "Party":
#             recs = recs[
#                 (scaled_df.loc[recs.index, 'danceability'] > 0) &
#                 (scaled_df.loc[recs.index, 'energy'] > 0)
#             ]
#
#         elif mood == "Chill":
#             recs = recs[scaled_df.loc[recs.index, 'energy'] < 0]
#
#     # show only top 5 after filtering
#     recs = recs.head(5)
#
#     st.subheader("✨ Recommended Songs")
#
#     for _, row in recs.iterrows():
#         img_url = get_itunes_image(row['Song name'], row['Singer'])
#
#         if img_url:
#             st.image(img_url, width=160)
#
#         st.write(f"🎵 **{row['Song name']}** — {row['Singer']}")
#         st.markdown("---")


import streamlit as st
import pandas as pd
import requests
from sklearn.preprocessing import StandardScaler
from sklearn.metrics.pairwise import cosine_similarity

# --------------------------------------------------
# Page config
# --------------------------------------------------
st.set_page_config(page_title="Song Recommendation System", layout="centered")

# --------------------------------------------------
# Load data
# --------------------------------------------------
@st.cache_data
def load_data():
    df = pd.read_csv("SingerAndSongs.csv")
    df = df.dropna(subset=['Song name'])
    df = df.reset_index(drop=True)
    return df

df = load_data()

# --------------------------------------------------
# Feature columns
# --------------------------------------------------
feature_cols = [
    'danceability',
    'energy',
    'acousticness',
    'instrumentalness',
    'liveness',
    'speechiness',
    'tempo',
    'loudness',
    'valence'
]

# --------------------------------------------------
# Scale features
# --------------------------------------------------
scaler = StandardScaler()
scaled_features = scaler.fit_transform(df[feature_cols])
scaled_df = pd.DataFrame(scaled_features, columns=feature_cols)

# --------------------------------------------------
# Cosine similarity
# --------------------------------------------------
cosine_sim = cosine_similarity(scaled_df)

# --------------------------------------------------
# Recommendation function
# --------------------------------------------------
def recommend_songs(song_name, top_n=5):
    idx = df[df['Song name'] == song_name].index[0]
    sim_scores = list(enumerate(cosine_sim[idx]))
    sim_scores = sorted(sim_scores, key=lambda x: x[1], reverse=True)
    sim_scores = sim_scores[1: top_n + 1]
    song_indices = [i[0] for i in sim_scores]
    return df.iloc[song_indices][['Song name', 'Singer']]

# --------------------------------------------------
# iTunes API for posters (NO LOGIN)
# --------------------------------------------------
def get_itunes_image(song, artist):
    query = f"{song} {artist}".replace(" ", "+")
    url = f"https://itunes.apple.com/search?term={query}&limit=1"

    try:
        response = requests.get(url).json()
        if response["resultCount"] > 0:
            return response["results"][0]["artworkUrl100"].replace("100x100", "300x300")
    except:
        pass

    return None

# --------------------------------------------------
# UI
# --------------------------------------------------
st.title("🎵 Song Recommendation System")
st.write("Select a song and filter recommendations by mood.")

# 🔹 Song selection
selected_song = st.selectbox(
    "🎧 Choose a song:",
    sorted(df['Song name'].unique())
)

# 🔹 NEW: Mood selector
mood = st.radio(
    "😊 Choose your mood:",
    ["Any", "Happy", "Sad", "Party", "Chill"],
    horizontal=True
)

# --------------------------------------------------
# Recommend button
# --------------------------------------------------
if st.button("🔍 Recommend"):
    recs = recommend_songs(selected_song, top_n=20)

    if mood != "Any":
        if mood == "Happy":
            recs = recs[scaled_df.loc[recs.index, 'valence'] > 0]

        elif mood == "Sad":
            recs = recs[scaled_df.loc[recs.index, 'valence'] < 0]

        elif mood == "Party":
            recs = recs[
                (scaled_df.loc[recs.index, 'danceability'] > 0) &
                (scaled_df.loc[recs.index, 'energy'] > 0)
            ]

        elif mood == "Chill":
            recs = recs[scaled_df.loc[recs.index, 'energy'] < 0]

    recs = recs.head(5).reset_index(drop=True)

    st.subheader("✨ Recommended Songs")

    for _, row in recs.iterrows():
        img_url = get_itunes_image(row['Song name'], row['Singer'])
        if img_url:
            st.image(img_url, width=160)

        st.write(f"🎵 **{row['Song name']}** — {row['Singer']}")
        st.markdown("---")

