import pandas as pd

DATA_PATH = "data/Music Info.csv"

def recommend_music(emotion, limit=10):
    df = pd.read_csv(DATA_PATH)

    # normalize column names
    df.columns = df.columns.str.strip().str.lower()

    if emotion == "happy":
        filtered = df[(df["valence"] > 0.6) & (df["energy"] > 0.5)]

    elif emotion == "sad":
        filtered = df[(df["valence"] < 0.4) & (df["energy"] < 0.5)]

    elif emotion == "angry":
        filtered = df[(df["energy"] > 0.7) & (df["valence"] < 0.5)]

    elif emotion == "relaxed":
        filtered = df[(df["energy"] < 0.4) & (df["acousticness"] > 0.5)]

    elif emotion == "energetic":
        filtered = df[(df["energy"] > 0.7) & (df["danceability"] > 0.6)]

    else:  # neutral fallback
        filtered = df.sample(min(limit, len(df)))

    # Select useful columns for UI
    return filtered[[
        "name", "artist", "genre", "valence", "energy", "tempo"
    ]].head(limit)
