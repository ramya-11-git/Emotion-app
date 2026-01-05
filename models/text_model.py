import re

EMOTION_KEYWORDS = {
    "happy": ["happy", "joy", "excited", "great", "awesome", "love"],
    "sad": ["sad", "down", "depressed", "cry", "unhappy"],
    "angry": ["angry", "mad", "furious", "rage"],
    "relaxed": ["calm", "peaceful", "relaxed", "chill"],
    "energetic": ["energetic", "active", "pump", "workout"]
}

def predict_text_emotion(text):
    text = text.lower()
    scores = {emotion: 0 for emotion in EMOTION_KEYWORDS}

    for emotion, keywords in EMOTION_KEYWORDS.items():
        for word in keywords:
            if re.search(rf"\b{word}\b", text):
                scores[emotion] += 1

    detected_emotion = max(scores, key=scores.get)
    return detected_emotion if scores[detected_emotion] > 0 else "neutral"
