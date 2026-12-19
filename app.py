import os
import json
from flask import Flask, request, jsonify, send_from_directory
from tensorflow.keras.models import load_model
import numpy as np
from PIL import Image

MODEL_PATH = "model.h5"
LABELS_PATH = "labels.json"
IMG_SIZE = (224, 224)

app = Flask(__name__, static_folder='static', static_url_path='/static')

model = None
labels = {}

def load_model_and_labels():
    global model, labels

    if model is None and os.path.exists(MODEL_PATH):
        model = load_model(MODEL_PATH)

    if os.path.exists(LABELS_PATH):
        with open(LABELS_PATH, 'r') as f:
            class_indices = json.load(f)

        # class_indices = {"scab": 0, "healthy": 1, ...}
        # Reverse it → {0: "scab", 1: "healthy", ...}
        labels = {v: k for k, v in class_indices.items()}


load_model_and_labels()


def prepare_image(file_stream):
    img = Image.open(file_stream).convert('RGB')
    img = img.resize(IMG_SIZE)
    arr = np.asarray(img) / 255.0
    arr = np.expand_dims(arr, axis=0)
    return arr


@app.route('/')
def index():
    return send_from_directory('static', 'index.html')


@app.route('/predict', methods=['POST'])
def predict():
    global model, labels

    if model is None or not labels:
        load_model_and_labels()

    if model is None:
        return jsonify({"error": "Model not found. Run train.py first."}), 400

    if 'image' not in request.files:
        return jsonify({"error": "No image provided"}), 400

    file = request.files['image']
    img_arr = prepare_image(file.stream)

    preds = model.predict(img_arr)[0]

    top_idx = int(np.argmax(preds))
    top_label = labels.get(top_idx, "unknown")
    top_prob = float(preds[top_idx])

    # Clean, neat dictionary of probabilities
    all_probs = {labels[i]: float(preds[i]) for i in range(len(preds))}

    return jsonify({
        "label": top_label,
        "probability": top_prob,
        "all_probs": all_probs
    })


if __name__ == "__main__":
    host = os.environ.get("HOST", "0.0.0.0")
    port = int(os.environ.get("PORT", 5000))
    app.run(host=host, port=port, debug=True)
    #cd "Apple_Leaf_FullStack_OptionA_Full"#