# RoadSentinel

AI-powered driver distraction detection using Deep Learning and Computer Vision.

## Overview

RoadSentinel is a driver-monitoring project designed to classify distracted driving behaviours from images using a 10-class image classification model.

## Model Architecture

- EfficientNetB0
- Global Average Pooling
- Dense classification head
- 10 output classes
- Input resolution: 224 × 224

## Dataset

State Farm Distracted Driver Detection dataset.

The dataset contains 10 driver behaviour categories:
- Safe driving
- Texting (right and left)
- Talking on phone (right and left)
- Operating radio
- Drinking
- Reaching behind
- Hair and makeup
- Talking to passenger

## Validation

Best validation accuracy: 82.73%

Validation was performed using a driver-independent split.

## Repository Contents

- `RoadSentinel_best_model.keras` – Best saved model
- `confusion_analysis.jpg` – Confusion matrix analysis
- `misclassified_samples.jpg` – Misclassified examples
- `p014_comparison.jpg` – Driver comparison
- `training_comparison.jpg` – Training performance comparison

## Technology Stack

Python, TensorFlow, Keras, EfficientNetB0, NumPy, Computer Vision.

## Disclaimer

This is an academic/research prototype and is not a certified vehicle safety system.
