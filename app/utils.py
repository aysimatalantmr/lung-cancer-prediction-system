import numpy as np
import tensorflow as tf
import joblib

model = tf.keras.models.load_model("model/lung_cancer_model.keras")
scaler = joblib.load("model/scaler.pkl")

def predict_risk(data_array):

    data_array = np.array(data_array).reshape(1, -1)

    data_scaled = scaler.transform(data_array)

    pred = model.predict(data_scaled)[0][0]

    return float(pred)