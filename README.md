# 🚗 RoadSentinel
### AI-Powered Driver Safety and Monitoring System

## Overview

RoadSentinel is an AI-powered driver safety monitoring system designed to improve road safety by identifying potential driver inattention and fatigue using computer vision and deep learning.

The project aims to monitor driver behaviour through a front-facing camera and detect two major risk factors:

1. **Driver Distraction Detection** – Identifying distracting activities and classifying driver behaviour.
2. **Driver Fatigue Detection** – Identifying signs of fatigue and drowsiness that may affect driving alertness.

RoadSentinel is being developed as a modular driver-monitoring system, with distraction detection currently implemented and fatigue detection under development.

## System Architecture

RoadSentinel is designed around two primary detection modules:

### 1. Driver Distraction Detection

This module uses a trained EfficientNetB0 deep learning model to classify driver behaviour into 10 original categories.

The predictions are subsequently mapped into three broader driver-status categories:

| Driver Status | Behaviour Classes |
|---|---|
| SAFE | c0 – Safe driving |
| MILDLY DISTRACTED | c5 – Operating radio; c9 – Talking to passenger |
| DISTRACTED | c1, c2, c3, c4, c6, c7, c8 |

**Current implementation:**
- Trained EfficientNetB0 model.
- 224 × 224 input resolution.
- 10-class behaviour classification.
- Three-level driver-status mapping.
- Live webcam inference.
- On-screen status alerts.

### 2. Driver Fatigue Detection

Fatigue detection is a major component of the overall RoadSentinel project.

This module is intended to identify signs of driver fatigue and drowsiness through visual analysis of the driver.

**Planned capabilities:**
- Eye-state monitoring.
- Detection of prolonged eye closure.
- Identification of drowsiness-related facial cues.
- Fatigue status classification.
- Integration with the overall driver-monitoring system.

**Development status:** Under development. The fatigue detection model has not yet been trained or validated.

## Model Architecture – Distraction Detection

The currently trained distraction detection model uses EfficientNetB0.

| Component | Configuration |
|---|---|
| Base Architecture | EfficientNetB0 |
| Input Resolution | 224 × 224 pixels |
| Feature Extraction | Global Average Pooling |
| Classification Head | Dropout and Dense layers |
| Original Output Classes | 10 |
| Broader Driver Statuses | 3 |
| Saved Model | `RoadSentinel_best_model.keras` |

## Dataset

The distraction detection module uses the **State Farm Distracted Driver Detection** dataset from Kaggle.

The dataset contains 22,424 labelled training images across 10 driver behaviour categories and 26 drivers.

| Class | Behaviour |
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

Dataset: [State Farm Distracted Driver Detection – Kaggle](https://www.kaggle.com/competitions/state-farm-distracted-driver-detection)

## Model Evaluation – Distraction Detection

The saved distraction detection model was evaluated on a newly constructed evaluation split.

| Metric | Result |
|---|---:|
| Evaluation Accuracy | 95.14% |
| Correct Predictions | 4,736 |
| Total Evaluated Images | 4,978 |
| Evaluation Loss | 0.1410 |

The original training split could not be verified against this evaluation split. Therefore, complete driver independence cannot be confirmed.

These metrics apply only to the distraction detection module, not the overall RoadSentinel system or fatigue detection.

## Live Camera Detection

The current live camera implementation demonstrates distraction detection using a webcam.

Features include:
- Webcam-based image capture.
- Real-time driver behaviour inference.
- Prediction of one of 10 behaviour classes.
- Mapping into three broader driver-status categories.
- On-screen distraction alerts.

Fatigue detection is not yet integrated into the live camera implementation.

## Repository Structure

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

## Technology Stack

- Python
- TensorFlow
- Keras
- EfficientNetB0
- NumPy
- OpenCV
- Deep Learning
- Computer Vision

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/SiyaSanjitDessai/RoadSentinel.git
cd RoadSentinel
```

### 2. Install dependencies

```bash
pip install tensorflow numpy opencv-python
```

### 3. Run image-based distraction prediction

```bash
python predict.py
```

### 4. Run live distraction detection

```bash
python live_camera.py
```

A working webcam is required for live camera detection.

## Future Scope

- Development and training of the fatigue detection model.
- Integration of distraction and fatigue detection into a unified monitoring pipeline.
- Improved real-time monitoring and alert generation.
- Integration with physical buzzer-based alert systems.
- IoT-based vehicle monitoring.
- Testing across different drivers, lighting conditions and camera positions.

## Project Status

| Component | Status |
|---|---|
| Distraction Detection Model | Trained |
| Three-Level Status Classification | Implemented |
| Image-Based Prediction | Implemented |
| Live Webcam Detection | Implemented |
| Fatigue Detection Model | Under development |
| Combined Distraction and Fatigue Monitoring | Planned |
| Physical Alert / IoT Integration | Planned |

## Disclaimer

RoadSentinel is an academic and research prototype. It is not a certified vehicle safety system and should not be used as a substitute for responsible driving or certified driver-assistance technology.
