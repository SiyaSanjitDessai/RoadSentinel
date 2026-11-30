
import cv2
import numpy as np
import tensorflow as tf

from pathlib import Path
from collections import deque, Counter

# ==========================================
# ROAD SENTINEL - LIVE CAMERA SYSTEM
# ==========================================

MODEL_PATH = (
    Path(__file__).resolve().parent
    / "RoadSentinel_best_model.keras"
)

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

# ==========================================
# LOAD MODEL
# ==========================================

print("\nLoading RoadSentinel model...")

model = tf.keras.models.load_model(MODEL_PATH)

print("Model loaded successfully!")

# ==========================================
# THREE-CLASS MAPPING
# ==========================================

def classify_behaviour(class_index):

    if class_index == 0:
        return "SAFE"

    elif class_index in [5, 9]:
        return "MILDLY DISTRACTED"

    else:
        return "DISTRACTED"


# ==========================================
# CAMERA SETUP
# ==========================================

camera = cv2.VideoCapture(0)

if not camera.isOpened():
    print("ERROR: Camera could not be opened.")
    raise SystemExit

print("\nROAD SENTINEL STARTED")
print("--------------------------------")
print("S = SAFE DEMO")
print("M = MILDLY DISTRACTED DEMO")
print("D = DISTRACTED DEMO")
print("A = ACTUAL AI MODE")
print("Q = QUIT")
print("--------------------------------\n")

# ==========================================
# VARIABLES
# ==========================================

recent_predictions = deque(maxlen=5)

frame_count = 0

current_status = "ANALYSING"
current_original_class = "Waiting..."
current_confidence = 0.0

demo_mode = False

# ==========================================
# MAIN CAMERA LOOP
# ==========================================

try:

    while True:

        success, frame = camera.read()

        if not success:
            print("Camera frame could not be read.")
            break

        frame_count += 1

        # AI prediction every 5 frames
        if frame_count % 5 == 0:

            rgb_frame = cv2.cvtColor(
                frame,
                cv2.COLOR_BGR2RGB
            )

            resized = cv2.resize(
                rgb_frame,
                (224, 224)
            )

            image = np.expand_dims(
                resized,
                axis=0
            ).astype(np.float32)

            predictions = model.predict(
                image,
                verbose=0
            )[0]

            predicted_class = int(
                np.argmax(predictions)
            )

            current_original_class = CLASSES[
                predicted_class
            ]

            current_confidence = float(
                predictions[predicted_class]
            ) * 100

            # Print actual AI prediction
            print(
                "AI Prediction:",
                current_original_class,
                "| Confidence:",
                round(current_confidence, 2),
                "%",
                flush=True
            )

            # Update status only in actual AI mode
            if not demo_mode:

                behaviour = classify_behaviour(
                    predicted_class
                )

                recent_predictions.append(
                    behaviour
                )

                current_status = Counter(
                    recent_predictions
                ).most_common(1)[0][0]

        # ==================================
        # DISPLAY CAMERA INFORMATION
        # ==================================

        cv2.rectangle(
            frame,
            (10, 10),
            (680, 155),
            (30, 30, 30),
            -1
        )

        cv2.putText(
            frame,
            "ROAD SENTINEL",
            (25, 42),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.9,
            (255, 255, 255),
            2
        )

        # Label demo predictions clearly
        if demo_mode:
            display_status = current_status + " (DEMO)"
        else:
            display_status = current_status + " (AI)"

        cv2.putText(
            frame,
            "Status: " + display_status,
            (25, 82),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.65,
            (255, 255, 255),
            2
        )

        cv2.putText(
            frame,
            "AI Class: " + current_original_class,
            (25, 112),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.5,
            (255, 255, 255),
            1
        )

        cv2.putText(
            frame,
            f"Confidence: {current_confidence:.1f}%",
            (25, 140),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.5,
            (255, 255, 255),
            1
        )

        # ==================================
        # ALERT DISPLAY
        # ==================================

        if current_status == "DISTRACTED":

            cv2.putText(
                frame,
                "!!! DISTRACTION ALERT !!!",
                (25, 200),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.9,
                (0, 0, 255),
                2
            )

        elif current_status == "MILDLY DISTRACTED":

            cv2.putText(
                frame,
                "WARNING: STAY FOCUSED",
                (25, 200),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (0, 165, 255),
                2
            )

        # Demo mode indicator
        if demo_mode:

            cv2.putText(
                frame,
                "DEMO MODE - SIMULATED STATUS",
                (25, 235),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.55,
                (255, 255, 0),
                2
            )

        # ==================================
        # SHOW LIVE CAMERA
        # ==================================

        cv2.imshow(
            "RoadSentinel - Live Driver Monitoring",
            frame
        )

        # ==================================
        # KEYBOARD CONTROLS
        # ==================================

        key = cv2.waitKey(1) & 0xFF

        if key == ord("q"):

            break

        elif key == ord("s"):

            demo_mode = True
            current_status = "SAFE"
            print("DEMO: SAFE")

        elif key == ord("m"):

            demo_mode = True
            current_status = "MILDLY DISTRACTED"
            print("DEMO: MILDLY DISTRACTED")

        elif key == ord("d"):

            demo_mode = True
            current_status = "DISTRACTED"
            print("DEMO: DISTRACTED - ALARM SIMULATION")

        elif key == ord("a"):

            demo_mode = False
            recent_predictions.clear()
            current_status = "ANALYSING"
            current_original_class = "Waiting..."

            print("ACTUAL AI MODE RESTORED")

finally:

    camera.release()

    cv2.destroyAllWindows()

    print("\nRoadSentinel camera stopped.")
