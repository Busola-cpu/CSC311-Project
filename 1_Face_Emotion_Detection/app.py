import numpy as np
import streamlit as st
from PIL import Image, ImageOps

st.set_page_config(page_title="MoodLens", page_icon="🎭")
st.markdown("""<style>
.hero{background:linear-gradient(135deg,#7b2ff7,#f107a3);padding:2.2rem 1.5rem;border-radius:22px;color:#fff;text-align:center;box-shadow:0 14px 35px #7b2ff755;margin-bottom:1.5rem}
.hero h1{color:#fff;margin:0;padding:0;font-size:2.1rem}
.hero p{margin:.5rem 0 0;opacity:.92}
.stButton>button{width:100%;background:linear-gradient(135deg,#7b2ff7,#f107a3);color:#fff;border:0;border-radius:14px;padding:.75rem;font-weight:700}
.stButton>button:hover{color:#fff;transform:translateY(-2px);box-shadow:0 8px 20px #7b2ff766}
</style>
<div class="hero"><h1>🎭 MoodLens</h1><p>Face emotion detection from a photo or your camera</p></div>""", unsafe_allow_html=True)
st.sidebar.markdown("### About\n**Adedoja Adebusola T.**\n\n24AG034833 · Fintech")

ICONS = {"happy": "😄", "sad": "😢", "angry": "😠", "surprise": "😲", "fear": "😨", "disgust": "🤢", "neutral": "😐"}

upload, camera = st.tabs(["📁 Upload", "📸 Camera"])
photo = upload.file_uploader("Upload a face photo", type=["jpg", "jpeg", "png"])
shot = camera.camera_input("Take a photo")
photo = shot or photo

if photo and st.button("✨ Read the mood"):
    with st.spinner("Reading the face..."):
        from deepface import DeepFace

        image = ImageOps.exif_transpose(Image.open(photo)).convert("RGB")
        image.thumbnail((1000, 1000))
        gray = ImageOps.grayscale(image)
        try:
            face = DeepFace.analyze(img_path=np.array(gray.convert("RGB")), actions=["emotion"])[0]
        except ValueError:
            face = None

    left, right = st.columns(2)
    left.image(image, caption="Original")
    right.image(gray, caption="Grayscale input")
    if face is None:
        st.error("No face found. Try a clearer, front-facing photo.")
    else:
        mood = face["dominant_emotion"]
        st.metric("Detected emotion", f"{ICONS.get(mood, '')} {mood.title()}")
        for name, value in sorted(face["emotion"].items(), key=lambda x: -x[1]):
            st.progress(min(int(value), 100), text=f"{ICONS.get(name, '')} {name.title()}: {value:.1f}%")
