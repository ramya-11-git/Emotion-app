import streamlit as st
import cv2
import numpy as np

from services.emotion_service import detect_emotion
from recommender.recommender import recommend_music

st.set_page_config(
    page_title="Emotion-Based Music Recommender",
    page_icon="🎵",
    layout="centered"
)

st.title("🎧 Emotion-Based Music Recommendation System")
st.caption("Detect your mood and enjoy music that matches your emotions")

st.sidebar.header("Input Options")
input_type = st.sidebar.radio("Choose how to detect emotion:", ["Text", "Camera"])

emotion = None

if input_type == "Text":
    user_text = st.text_area("Describe how you are feeling:")

    if st.button("Analyze Emotion"):
        if user_text.strip():
            emotion = detect_emotion("text", user_text)
        else:
            st.warning("Please enter some text.")

else:
    frame = st.camera_input("Capture your facial expression")

    if frame is not None:
        image_bytes = np.asarray(bytearray(frame.read()), dtype=np.uint8)
        image = cv2.imdecode(image_bytes, cv2.IMREAD_COLOR)
        emotion = detect_emotion("image", image)

if emotion:
    st.subheader("Detected Emotion")
    st.success(emotion.upper())

    songs = recommend_music(emotion, limit=10)

    st.subheader("Recommended Songs")

    if songs.empty:
        st.info("No songs available for this emotion.")
    else:
        st.dataframe(songs, use_container_width=True)
