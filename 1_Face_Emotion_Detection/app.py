import numpy as np
import streamlit as st
from PIL import Image, ImageOps

st.title("Face Emotion Detection System")
source = st.radio("Photo source", ["Upload", "Camera"], horizontal=True)
if source == "Upload":
    photo = st.file_uploader("Upload a face photo", type=["jpg", "jpeg", "png"])
else:
    photo = st.camera_input("Take a photo")

if photo and st.button("Detect emotion"):
    with st.spinner("Loading the model..."):
        from deepface import DeepFace

        image = ImageOps.exif_transpose(Image.open(photo)).convert("RGB")
        image.thumbnail((1000, 1000))
        gray = ImageOps.grayscale(image)
        pixels = np.array(gray.convert("RGB"))
        try:
            face = DeepFace.analyze(img_path=pixels, actions=["emotion"])[0]
        except ValueError:
            face = None

    st.image(gray, caption="Grayscale image given to the model")
    if face is None:
        st.error("No face found. Try a clearer, front-facing photo.")
    else:
        st.success(f"Emotion: {face['dominant_emotion'].title()}")
        st.bar_chart({k: float(v) for k, v in face["emotion"].items()})
