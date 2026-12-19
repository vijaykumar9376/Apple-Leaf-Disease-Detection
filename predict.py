import json
import numpy as np
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image
import sys

MODEL_PATH = "model.h5"
LABELS_PATH = "labels.json"

def load_labels(path):
    with open(path, "r") as f:
        d = json.load(f)
    return {v: k for k, v in d.items()}

def preprocess(img_path, target_size=(224,224)):
    img = image.load_img(img_path, target_size=target_size)
    x = image.img_to_array(img)
    x = x / 255.0
    x = np.expand_dims(x, axis=0)
    return x

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python predict.py path/to/image.jpg")
        sys.exit(1)
    img_path = sys.argv[1]

    model = load_model(MODEL_PATH)
    labels = load_labels(LABELS_PATH)

    x = preprocess(img_path)
    preds = model.predict(x)[0]
    top_idx = preds.argmax()
    top_prob = float(preds[top_idx])
    label = labels[top_idx]
    print({"label": label, "probability": top_prob})
