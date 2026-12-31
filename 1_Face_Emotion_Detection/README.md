# Face Emotion Detection
**Name:** Adedoja Adebusola T.  
**Matric No:** 24AG034833  
**Program:** Fintech

**Live demo:** https://csc311-project-nkthxdakp8phyau6wjactf.streamlit.app/

## What it does
A context-aware system that reads the emotion on a face from an uploaded or camera photo.

## How it works
The photo is converted to grayscale, DeepFace finds the face, and its pre-trained model scores seven emotions. The model was not retrained.

## How to run
    pip install -r requirements.txt
    streamlit run app.py

## Limitations
Results can be wrong with poor lighting, side views or covered faces, and have not been measured on Nigerian faces.
