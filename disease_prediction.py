import tensorflow as tf
import numpy as np
from PIL import Image
import os

MODEL_PATH = os.path.join(os.path.dirname(__file__), "disease_detection_cnn.h5")
cnn_model = tf.keras.models.load_model(MODEL_PATH)

classes = [
    "pepper_bell_Bacterial_spot",
    "pepper_bell_healthy",
    "Potato_Early_blight",
    "Potato_healthy",
    "Potato_Late_blight",
    "Tomato_Target_Spot",
    "Tomato_mosaic_virus",
    "Tomato_YellowLeaf_Curl_Virus",
    "Tomato_Bacterial_spot",
    "Tomato_Early_blight",
    "Tomato_healthy",
    "Tomato_Late_blight",
    "Tomato_Leaf_Mold",
    "Tomato_Septoria_leaf_spot",
    "Tomato_Spider_mites"
]

def predict_disease(image_path):
    
    img = Image.open(image_path).convert("RGB")
    img = img.resize((224, 224))
    
    img = np.array(img) / 255.0
    img = np.expand_dims(img, axis=0)

    prediction = cnn_model.predict(img, verbose=0)[0]
    
    class_index = np.argmax(prediction)
    disease = classes[class_index]
    
    confidence = np.max(prediction)

    top3 = sorted(zip(classes, prediction), key=lambda x: x[1], reverse=True)[:3]

    return disease, confidence, top3


# Test
image_path = "test_leaf.jpg"
disease, confidence, top3 = predict_disease(image_path)

print("\n Predicted Disease:", disease)
print(" Confidence:", round(confidence * 100, 2), "%")

print("\n Top 3 Predictions:")
for d, prob in top3:
    print(f"{d} → {round(prob * 100, 2)}%")