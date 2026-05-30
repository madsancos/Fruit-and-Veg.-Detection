import streamlit as st
import tensorflow as tf
from PIL import Image, ImageOps
import numpy as np
from tensorflow.keras.applications.resnet50 import preprocess_input

# Sayfa ayarları 
st.set_page_config(
    page_title="Meyve ve Sebze Tanıma Sistemi",
    page_icon="🍎",
    layout="centered"
)

#  Modeli yükleme 
@st.cache_resource
def load_my_model():
    
    model = tf.keras.models.load_model('FaVResNet50.keras')
    return model

model = load_my_model()

#  Sınıf isimlerini tanımlama
class_names = ['apple', 'banana', 'beetroot', 'bell pepper', 'cabbage', 'capsicum', 
               'carrot', 'cauliflower', 'chilli pepper', 'corn', 'cucumber', 'eggplant', 
               'garlic', 'ginger', 'grapes', 'jalepeno', 'kiwi', 'lemon', 'lettuce', 
               'mango', 'onion', 'orange', 'paprika', 'pear', 'peas', 'pineapple', 
               'pomegranate', 'potato', 'raddish', 'soy beans', 'spinach', 'sweetcorn', 
               'sweetpotato', 'tomato', 'turnip', 'watermelon']

# Fonksiyon Tanımı 
def import_and_predict(image_data, model):
    #  Resmi boyutlandırma
    size = (224, 224)
    image = ImageOps.fit(image_data, size, Image.Resampling.LANCZOS)
    
    #  Array'e çevirme
    img_array = np.asarray(image)
    
       
    # ResNet50'nin orijinal ön işlemesini uygulama
    img_preprocessed = preprocess_input(img_array)
   
   
    
    # Boyut Ekleme 
    img_reshape = np.expand_dims(img_preprocessed, axis=0)
    
    
    
    # Tahmin
    prediction = model.predict(img_reshape)
    return prediction

# --- Arayüz Elemanları ---
st.title("🍎 Meyve ve Sebze Sınıflandırma")
st.write("ResNet50 Modeli ile Anlık Tespit")

file = st.file_uploader("Lütfen bir meyve veya sebze fotoğrafı yükleyin", type=["jpg", "png", "jpeg"])

if file is None:
    st.text("Henüz bir resim yüklenmedi.")
else:
    image = Image.open(file)
    st.image(image, caption='Yüklenen Fotoğraf', use_container_width=True)
    
    # Tahmin mekanizmasını çalıştır 
    with st.spinner('ResNet50 Görüntüyü İşliyor...'):
        predictions = import_and_predict(image, model)
    
    score = np.max(predictions)
    predicted_class = class_names[np.argmax(predictions)]

    st.markdown("---")
    
    # Karar Mekanizması
    if score > 0.70:
        st.success(f"### 🎯 Sonuç: **{predicted_class.upper()}**")
        st.metric(label="Tahmin Güveni", value=f"%{score*100:.1f}")
        st.progress(float(score)) 
    elif score > 0.40:
        st.warning(f"🧐 Modelimiz tam emin olamadı (Güven: %{score*100:.1f}).")
        st.info(f"Bu bir **{predicted_class.upper()}** olabilir mi? Lütfen daha net bir fotoğraf deneyin.")
    else:
        st.error("⚠️ Model bu nesneyi tanımakta çok zorlandı. Farklı bir fotoğraf deneyin.")

st.divider()
st.caption("Serdar ÖNAL | İnşaat Mühendisi & Yapay Zeka Geliştiricisi   2026")