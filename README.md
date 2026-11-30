# 🚗 RoadSentinel
### AI-Powered Driver Distraction Detection System

RoadSentinel is a deep learning-based driver monitoring project designed to detect distracted driving behaviours using computer vision and a front-facing camera.

The system uses an EfficientNetB0 image classification model to identify 10 individual driver behaviours and maps them into **3 broader driver-status categories: SAFE, MILDLY DISTRACTED and DISTRACTED** for easier monitoring and alert generation.

---

## 📌 Project Overview

RoadSentinel aims to support safer driving by identifying behaviours that may indicate driver distraction.

The system:
- Captures driver images through a front-facing camera.
- Analyses driver behaviour using a trained deep learning model.
- Classifies behaviour into 10 original categories.
- Maps predictions into 3 broader driver-status categories.
- Displays the detected status through on-screen alerts.

## 🧠 Model Architecture

The project uses **EfficientNetB0**, a convolutional neural network architecture, for driver behaviour classification.

| Component | Configuration |
|---|---|
| Base Architecture | EfficientNetB0 |
| Input Resolution | 224 × 224 pixels |
| Feature Extraction | Global Average Pooling |
| Classification Head | Dropout and Dense layers |
| Original Output Classes | 10 |
| Driver Status Categories | 3 |
| Saved Model | `RoadSentinel_best_model.keras` |

### Original 10-Class Behaviour Classification

The trained model predicts one of the following behaviours:

| Class | Driver Behaviour |
|---|---|
| c0 | Safe driving |
| c1 | Texting right |
| c2 | Talking on phone right |
| c3 | Texting left |
| c4 | Talking on phone left |
| c5 | Operating radio |
| c6 | Drinking |
| c7 | Reaching behind |
| c8 | Hair and makeup |
| c9 | Talking to passenger |

## 🚦 Three-Level Driver Status Classification

For easier interpretation and monitoring, the 10 original predictions are grouped into three broader categories.

| Driver Status | Mapped Behaviour Classes |
|---|---|
| 🟢 SAFE | c0 – Safe driving |
| 🟡 MILDLY DISTRACTED | c5 – Operating radio; c9 – Talking to passenger |
| 🔴 DISTRACTED | c1, c2, c3, c4, c6, c7, c8 |

**Important:** The model internally predicts 10 classes. The three driver-status categories are produced by mapping those predictions into broader monitoring statuses.

## 📂 Dataset

RoadSentinel uses the **State Farm Distracted Driver Detection** dataset from Kaggle.

Dataset characteristics:
- 22,424 labelled training images.
- 10 driver behaviour categories.
- 26 different drivers.
- Images used for supervised image classification.

Dataset source: [State Farm Distracted Driver Detection – Kaggle](https://www.kaggle.com/competitions/state-farm-distracted-driver-detection)

## 📊 Model Evaluation

The saved model was evaluated on a newly constructed evaluation split.

| Metric | Result |
|---|---:|
| Evaluation Accuracy | 95.14% |
| Correct Predictions | 4,736 |
| Total Evaluated Images | 4,978 |
| Evaluation Loss | 0.1410 |

The evaluation results represent performance on the newly constructed split. The original training split could not be verified against this evaluation split, so complete driver independence cannot be confirmed.

## 📷 Live Camera Detection

RoadSentinel includes a live camera inference script that uses a webcam to demonstrate driver behaviour detection.

The live camera module:
- Opens a webcam feed.
- Processes captured frames using the trained model.
- Predicts driver behaviour.
- Maps predictions into one of the three driver-status categories.
- Displays the predicted behaviour and confidence.
- Provides on-screen status alerts.

The current implementation demonstrates software-based monitoring and on-screen alerts.

## 🗂️ Repository Structure

```text
RoadSentinel/
│
├── RoadSentinel_best_model.keras
│
├── predict.py
├── live_camera.py
├── evaluate_model.py
├── audit_split.py
│
├── confusion_analysis.jpg
├── misclassified_samples.jpg
├── p014_comparison.jpg
├── training_comparison.jpg
│
└── README.md
```

## ⚙️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| TensorFlow | Deep learning framework |
| Keras | Model development and inference |
| EfficientNetB0 | Image classification architecture |
| NumPy | Numerical operations |
| OpenCV | Image processing and webcam capture |
| Computer Vision | Driver behaviour analysis |

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/SiyaSanjitDessai/RoadSentinel.git
cd RoadSentinel
```

### 2. Install dependencies

```bash
pip install tensorflow numpy opencv-python
```

### 3. Run image-based prediction

```bash
python predict.py
```

### 4. Run live camera detection

```bash
python live_camera.py
```

A working webcam is required for live camera detection.

## ⚠️ Limitations

- The current model focuses on driver distraction classification.
- Live detection requires a working camera.
- The three driver-status categories are based on mapped model predictions.
- Alerts are currently displayed on screen.
- Physical buzzer and IoT hardware integration are not implemented.
- The model has not been certified or validated for real-world vehicle safety deployment.

## 🔮 Future Scope

- Integration with physical buzzer-based alert systems.
- IoT-based vehicle monitoring.
- Improved real-time inference performance.
- Further testing across diverse drivers, lighting conditions and camera positions.
- Expansion towards additional driver-safety monitoring capabilities.

## 👥 Project

**RoadSentinel** is an academic project focused on applying deep learning and computer vision to driver distraction detection.

**GitHub Repository:** [SiyaSanjitDessai/RoadSentinel](https://github.com/SiyaSanjitDessai/RoadSentinel)

## 📄 Disclaimer

RoadSentinel is an academic and research prototype. It is not a certified vehicle safety system and should not be used as a substitute for responsible driving or certified driver-assistance technology.
