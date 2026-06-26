# 🏥 Lung Cancer AI System (Two-Stage Triage)

This project is an AI-based clinical decision support system that predicts lung cancer risk using a two-stage architecture:

## 🧠 Architecture

### Stage 1: ANN (Risk Prediction)
- Uses clinical + lifestyle data
- Outputs risk score (0–1)

### Stage 2: CNN (CT Scan Analysis)
- Activated only for high-risk patients
- Analyzes CT images for final diagnosis

---

## 🚀 Features

- Django web application
- ANN-based risk scoring model
- Bootstrap UI
- Two-stage intelligent triage system
- CNN-ready pipeline

---

## 🧪 Tech Stack

- Python
- Django
- TensorFlow / Keras
- Scikit-learn
- Bootstrap

---

## 📊 Model Performance

- Accuracy: 96%
- Recall: 96%
- AUC: ~0.97

---

## 📌 Workflow

Patient Data → ANN → Risk Score → CNN (if high risk) → Diagnosis

---


## ⚠️ Disclaimer

This project is for educational and research purposes only.
Not intended for clinical use.
