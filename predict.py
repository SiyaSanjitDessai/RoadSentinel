import tensorflow as tf
import numpy as np
import argparse
from pathlib import Path

CLASSES = [
    "Safe driving",
    "Texting right",
    "Talking on phone right",
    "Texting left",
    "Talking on phone left",
    "Operating radio",
    "Drinking",
    "Reaching behind",
    "Hair and makeup",
    "Talking to passenger"
]

MODEL_PATH = Path(__file__).resolve().parent / "RoadSentinel_best_model.keras"

def predict(image_path):
    model = tf.keras.models.load_model(MODEL_PATH)

    image = tf.keras.utils.load_img(
        image_path,
        target_size=(224, 224)
    )

    image = tf.keras.utils.img_to_array(image)
    image = np.expand_dims(image, axis=0)

    predictions = model.predict(image, verbose=0)[0]

    predicted_class = int(np.argmax(predictions))

    print("\nROAD SENTINEL PREDICTION")
    print("-----------------------")
    print("Behaviour:", CLASSES[predicted_class])
    print("Class:", f"c{predicted_class}")
    print("Confidence:", f"{predictions[predicted_class] * 100:.2f}%")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("image", help="Path to driver image")
    args = parser.parse_args()

    predict(args.image)
