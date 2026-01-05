import numpy as np
import cv2
from tensorflow.keras.models import load_model

MODEL_PATH = "models/mobilenetv2.keras"

# 🔥 USE OPENCV'S BUILT-IN HAARCASCADE PATH
FACE_CASCADE_PATH = cv2.data.haarcascades + "haarcascade_frontalface_default.xml"

EMOTIONS = ["angry", "happy", "sad", "neutral", "surprise"]
IMG_SIZE = 128

# Load model once
model = load_model(MODEL_PATH)

def preprocess_face(face):
    face = cv2.cvtColor(face, cv2.COLOR_BGR2RGB)
    face = cv2.resize(face, (IMG_SIZE, IMG_SIZE))
    face = face / 255.0
    face = np.expand_dims(face, axis=0)
    return face

def predict_image_emotion(image):
    face_cascade = cv2.CascadeClassifier(FACE_CASCADE_PATH)

    if face_cascade.empty():
        return "neutral"

    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    faces = face_cascade.detectMultiScale(
        gray,
        scaleFactor=1.3,
        minNeighbors=5
    )

    if len(faces) == 0:
        return "neutral"

    # Take largest detected face
    x, y, w, h = max(faces, key=lambda f: f[2] * f[3])
    face = image[y:y+h, x:x+w]

    processed = preprocess_face(face)
    preds = model.predict(processed, verbose=0)[0]

    idx = np.argmax(preds)
    confidence = preds[idx]

    return EMOTIONS[idx] if confidence >= 0.35 else "neutral"
