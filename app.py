import joblib
import gradio as gr 
model = joblib.load("content/sample_data/model.pkl")
cv = joblib.load("content/sample_data/cv.pkl")
