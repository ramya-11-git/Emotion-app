from models.text_model import predict_text_emotion
from models.image_model import predict_image_emotion

def detect_emotion(input_type, input_data):
    if input_type == "text":
        return predict_text_emotion(input_data)
    elif input_type == "image":
        return predict_image_emotion(input_data)
    else:
        raise ValueError("Invalid input type")
