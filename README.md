# 🎵 Emotion-Based Music Recommendation System

An AI-powered application that detects a user's emotion through **text input or facial expressions**
and recommends music that matches the detected mood.

This project combines **computer vision**, **basic NLP**, and **music feature analysis**
to deliver a personalized and interactive music recommendation experience using **Streamlit**.

---

## 🚀 Features

- 🧠 Emotion detection from **text input**
- 📸 Facial emotion recognition using **CNN + OpenCV**
- 🎶 Emotion-based music recommendations
- 🎛 Uses Spotify-style audio features (valence, energy, danceability, tempo)
- 🖥 Interactive web interface built with **Streamlit**

---

## 🧠 Emotion Detection

### 1️⃣ Text-Based Emotion Detection
- Keyword-based NLP approach
- Lightweight, fast, and explainable
- Detects emotions such as:
  - `happy`
  - `sad`
  - `angry`
  - `relaxed`
  - `energetic`
  - `neutral`

### 2️⃣ Facial Emotion Detection
- Face detection using **OpenCV Haar Cascade**
- Emotion classification using a **CNN model**
- Model input shape: `128 × 128 × 3`
- Confidence threshold applied to reduce false predictions
- Defaults to `neutral` when no face is detected

---

## 🎶 Music Recommendation Logic

The dataset does not contain explicit emotion labels.  
Instead, emotions are inferred dynamically using audio features:

| Emotion     | Feature Logic |
|------------|---------------|
| Happy      | High valence + high energy |
| Sad        | Low valence + low energy |
| Angry      | High energy + low valence |
| Relaxed    | Low energy + high acousticness |
| Energetic  | High energy + high danceability |
| Neutral    | Random fallback |

---

## 🛠 Technologies Used

- **Python**
- **Streamlit**
- **TensorFlow / Keras**
- **OpenCV**
- **NumPy**
- **Pandas**

---

## 📂 Project Structure

```
emotion-app/
├── app.py
├── README.md
├── requirements.txt
├── services/
│   └── emotion_service.py
├── models/
│   ├── image_model.py
│   ├── text_model.py
│   └── mobilenetv2.keras
├── recommender/
│   └── recommender.py
├── data/
│   └── Music Info.csv
```

---

## ▶️ How to Run the Project

### 1️⃣ Clone the repository
```bash
git clone https://github.com/your-username/emotion-based-music-recommender.git
cd emotion-based-music-recommender
```

### 2️⃣ Install dependencies
```bash
pip install -r requirements.txt
```

### 3️⃣ Run the application
```bash
streamlit run app.py
```

---

## 📌 Use Cases

- Mood-based music discovery
- Emotion-aware recommendation engines
- AI-powered entertainment systems
- Machine Learning & Computer Vision demo project

---

## ⚠️ Limitations

- Facial emotion detection accuracy depends on lighting and camera quality
- Webcam-based detection may struggle with extreme face angles
- Text emotion detection is rule-based (not deep NLP)

---

## 🚀 Future Enhancements

- Spotify API integration for real-time music playback
- User authentication and listening history
- Improved deep learning models
- Deployment on Streamlit Cloud or AWS
- Mobile-responsive UI

---

## 💼 Resume Highlight

> Developed an emotion-based music recommendation system using facial expression recognition and text-based emotion detection, integrating CNN models, OpenCV, and Streamlit for real-time personalized music recommendations.

---

## 📜 License

This project is intended for educational and demonstration purposes.
