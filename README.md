# T-Virus Outbreak ML Simulation

An agent-based machine learning simulation inspired by the fictional T-Virus outbreak in Raccoon City.

This project combines:
- epidemic simulation
- spatial-temporal feature engineering
- machine learning prediction
- animated outbreak visualization
- geospatial heatmaps

to model and forecast infection spread dynamics.

---

# Demo

![T-Virus Simulation](assets/tvirus_outbreak.gif)
---

# System Architecture

![Architecture Diagram](assets/architecture_diagram.png)

---

# Features

- Agent-based outbreak simulation
- Dynamic civilian movement system
- Infection spread mechanics
- Spatial hotspot detection
- Machine learning infection forecasting
- Animated outbreak heatmaps
- Live outbreak growth dashboard
- Risk prediction visualization

---

# Machine Learning Pipeline

## 1. Simulation

Synthetic outbreak data is generated using:
- moving agents
- infection proximity rules
- timestep progression

---

## 2. Feature Engineering

Engineered features include:
- x/y spatial coordinates
- timestep progression
- nearby infected population
- infection risk score

---

## 3. Prediction Target

The ML model predicts:

> Whether an individual becomes infected during the next timestep.

---

## 4. Model Training

Model:
- Logistic Regression Classifier

Libraries:
- scikit-learn
- pandas
- numpy

---

# Results

## Model Performance

- Accuracy: 98%
- Precision: 97%
- Recall: 89%

The model successfully learned spatial-temporal outbreak dynamics and hotspot formation patterns.

---

# Visualization System

The project includes:
- animated outbreak replay
- infection heatmaps
- outbreak growth curves
- real-time dashboard visualization

---

# Technologies Used

- Python
- pandas
- numpy
- matplotlib
- scikit-learn
- Jupyter Notebook

---

# Project Structure

```
tvirus_ML-proj/
│
├── data/
├── models/
├── notebooks/
├── simulation/
├── visualization/
├── assets/
├── main.py
└── README.md
```

---

# Future Improvements

Potential future upgrades:
- probabilistic infection spread
- quarantine simulation
- reinforcement learning containment
- zombie pursuit behavior
- network-based spread modeling

---

# Author

Machine learning portfolio project focused on simulation systems, predictive modeling, and outbreak visualization.