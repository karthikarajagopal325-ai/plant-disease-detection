import numpy as np
import tensorflow as tf
from tensorflow.keras.preprocessing import image
import json
import os
from dotenv import load_dotenv
import google.generativeai as genai
from PIL import Image

# Load environment variables
load_dotenv()

MODEL_PATH = 'plant_disease_model.keras'
MAPPING_PATH = 'class_indices.json'
API_KEY = os.getenv('AI_AGENT_API_KEY')

_model = None
_class_names = None

# Configure Gemini
if API_KEY:
    genai.configure(api_key=API_KEY)

def load_resources():
    global _model, _class_names
    if _model is None:
        if os.path.exists(MODEL_PATH):
            try:
                _model = tf.keras.models.load_model(MODEL_PATH)
            except Exception as e:
                print(f"Error loading model: {e}")
        else:
            print(f"Warning: {MODEL_PATH} not found.")

    if _class_names is None:
        if os.path.exists(MAPPING_PATH):
            with open(MAPPING_PATH, 'r') as f:
                _class_names = json.load(f)
        else:
            print(f"Warning: {MAPPING_PATH} not found.")

def predict_disease(image_path):
    # --- Local ML Logic ---
    load_resources()
    
    # Preprocess image
    try:
        img = image.load_img(image_path, target_size=(224, 224))
        img_array = image.img_to_array(img)
        img_array = np.expand_dims(img_array, axis=0)
        img_array = img_array / 255.0

        if _model is not None and _class_names is not None:
            predictions = _model.predict(img_array)
            class_idx = str(np.argmax(predictions[0]))
            confidence = float(predictions[0][int(class_idx)]) * 100
            
            # Get class name from mapping
            raw_name = _class_names.get(class_idx, "Unknown Disease")
            result = raw_name.replace('___', ' ').replace('_', ' ')
            return result, confidence
    except Exception as e:
        print(f"Local ML Error: {e}")

    return "Healthy/Unknown", 0.0
