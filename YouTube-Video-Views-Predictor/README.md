<div align="center">

# 🎬 YouTube Video Views Predictor

**`🎈 Streamlit App`** • **`📈 Linear Regression`** • **`🐍 Python`**

👉 **[Click Here to Open Live Web App](https://streamlit.app)**

An interactive Machine Learning web application that predicts a YouTube video's **first 24-hour views** based on video duration and thumbnail attractiveness.

</div>

---

## 📌 Overview
Content creators often struggle to estimate how structural factors impact early video reach. This project uses a **Multiple Linear Regression** model to forecast expected 24-hour views and provides actionable feedback on thumbnail quality.

### ✨ Key Features
* **Real-Time Prediction:** Instant view estimation using interactive sliders.
* **Actionable Insights:** Smart feedback system advising creators on thumbnail optimization.
* **Lightweight & Fast:** Pre-trained serialized model (`Joblib`) for zero-latency predictions.

---

## 🧠 Model & Tech Stack
* **Algorithm:** Linear Regression (Minimizing Mean Squared Error Cost Function J(w,b))
* **Input Features:**
  * `video_length_mins`: Duration of the video (2 to 30 minutes)
  * `thumbnail_score`: Subjective attractiveness rating (1 to 10 scale)
* **Target Variable:** `views_k` (First 24-hour views in thousands)
* **Tools Used:** Python, Pandas, NumPy, Scikit-Learn, Joblib, Streamlit

---

## 📂 Project Structure
```text
YouTube-Video-Views-Predictor/
├── app.py                # Streamlit frontend web application
├── train.py              # Model training, cost evaluation & serialization script
├── youtube_model.pkl     # Saved Linear Regression model
├── requirements.txt      # Python dependencies for deployment
└── README.md             # Project documentation
```

---

## 🚀 Run Locally

1. **Navigate to the project folder:**
   ```bash
   cd YouTube-Video-Views-Predictor
   ```
2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
3. **Train the model (optional, `.pkl` is already included):**
   ```bash
   python train.py
   ```
4. **Launch the web app:**
   ```bash
   streamlit run app.py
   ```
