import sys
import os
sys.path.append('.')

from detection.ml_logic import predict_disease

# Test with an image
image_path = 'media/predictions/anthracnose-1.jpg'
if os.path.exists(image_path):
    result, conf = predict_disease(image_path)
    print(f"Prediction: {result}")
    print(f"Confidence: {conf}")
else:
    print("Image not found")