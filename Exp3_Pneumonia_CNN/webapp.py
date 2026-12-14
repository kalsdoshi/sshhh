import streamlit as st
import numpy as np
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image

@st.cache_resource
def get_model():
    return load_model('cnn_pneumonia.keras')

cnn = get_model()
st.title('X-Ray Classification (Pneumonia / Normal)')
uploaded = st.file_uploader('Upload a chest X-ray', type=['jpg', 'jpeg', 'png'])
if uploaded is not None:
    img = image.load_img(uploaded, target_size=(150, 150), color_mode='grayscale')
    st.image(img)
    x = np.expand_dims(image.img_to_array(img) / 255, axis=0)
    p = cnn.predict(x)[0][0]
    st.write(f'Pneumonia ({p:.2%})' if p >= 0.5 else f'Normal ({1 - p:.2%})')
