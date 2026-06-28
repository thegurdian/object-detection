from flask import Flask, render_template, request, jsonify
import tensorflow as tf
from PIL import Image
import numpy as np

# Create Flask app
app = Flask(__name__)

# Load the trained model
model = tf.keras.models.load_model("model.keras")

# CIFAR-10 class names
classes = [
    "airplane",
    "automobile",
    "bird",
    "cat",
    "deer",
    "dog",
    "frog",
    "horse",
    "ship",
    "truck"
]

# -----------------------------
# Image Preprocessing Function
# -----------------------------
def preprocess(image):
    # Convert image to RGB
    image = image.convert("RGB")

    # Resize to 32x32
    image = image.resize((32, 32))

    # Convert to NumPy array
    image = np.array(image)

    # Normalize pixel values
    image = image.astype("float32") / 255.0

    # Add batch dimension
    image = np.expand_dims(image, axis=0)

    return image


# -----------------------------
# Home Page
# -----------------------------
import os

@app.route("/")
def home():
    print("Current directory:", os.getcwd())
    print("Template exists:", os.path.exists("templates/index.html"))
    return render_template("index.html")


# -----------------------------
# Prediction Route
# -----------------------------
@app.route("/predict", methods=["POST"])
def predict():

    # Check if file exists
    if "image" not in request.files:
        return jsonify({
            "error": "No image uploaded"
        })

    file = request.files["image"]

    if file.filename == "":
        return jsonify({
            "error": "Please select an image"
        })

    try:
        # Open image
        image = Image.open(file)

        # Preprocess image
        image = preprocess(image)

        # Predict
        prediction = model.predict(image)

        # Highest probability class
        class_index = np.argmax(prediction)

        confidence = float(np.max(prediction))

        return jsonify({
            "prediction": classes[class_index],
            "confidence": round(confidence * 100, 2)
        })

    except Exception as e:
        return jsonify({
            "error": str(e)
        })


# -----------------------------
# Run Flask
# -----------------------------
if __name__ == "__main__":
    app.run(debug=True)