import os
import streamlit as st
import joblib
import numpy as np

st.set_page_config(page_title="YouTube Views Predictor", page_icon="🎬", layout="centered")

current_dir = os.path.dirname(os.path.abspath(__file__))
model_path = os.path.join(current_dir, 'youtube_model.pkl')
model = joblib.load(model_path)

st.title("YouTube Video Views Predictor")
st.markdown("Estimate your video's **first 24-hour performance** using a Linear Regression ML model.")
st.divider()

col1, col2 = st.columns(2)
with col1:
    length = st.slider("Video Duration (Minutes)", min_value=2, max_value=30, value=10)
with col2:
    thumb_score = st.slider("Thumbnail Attractiveness (1–10)", min_value=1, max_value=10, value=8)

if st.button("Predict Views", type="primary", use_container_width=True):
    user_input = np.array([[length, thumb_score]])
    predicted_views = model.predict(user_input)[0]
    total_views = max(0, int(predicted_views * 1000))
    
    st.divider()
    st.metric(label="Estimated 24-Hour Views", value=f"{total_views:,} Views", delta=f"{predicted_views:.1f}K")
    
    if thumb_score >= 8:
        st.success("High Click-Through Potential! Your thumbnail score is driving strong reach.")
    else:
        st.info("Tip: Improving your thumbnail score above 8 can significantly boost views.")
