<p align="center">
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/TensorFlow-FF6F00?style=for-the-badge&logo=tensorflow&logoColor=white" alt="TensorFlow" />
  <img src="https://img.shields.io/badge/Keras-D00000?style=for-the-badge&logo=keras&logoColor=white" alt="Keras" />
  <img src="https://img.shields.io/badge/ResNet50-00599C?style=for-the-badge&logo=target&logoColor=white" alt="ResNet50" />
  <img src="https://img.shields.io/badge/MobileNetV2-4CAF50?style=for-the-badge&logo=android&logoColor=white" alt="MobileNetV2" />
  <img src="https://img.shields.io/badge/Gradio-FFBB00?style=for-the-badge&logo=huggingface&logoColor=black" alt="Gradio" />
</p>

<br>

# 🍎 Fruit and Vegetable Detection AI: Endüstriyel Sınıflandırma Sistemi

Bu proje; akıllı tarım teknolojileri, gıda lojistiği ve otomatik envanter yönetimi süreçlerinde kullanılmak üzere tasarlanmış, yüksek hassasiyetli bir **Computer Vision** çalışmasıdır. Proje kapsamında, özgün CNN mimarilerinden endüstriyel Transfer Learning modellerine kadar geniş bir spektrumda karşılaştırmalı analizler yapılmıştır.

## 🏗️ Model Mimarisi ve Benchmark Analizi
Eğitim sürecinde 4 farklı mimari test edilmiş; doğruluk, hız ve verimlilik dengesi gözetilerek **ResNet50** "Şampiyon Model" olarak seçilmiştir.

| Mimari | Doğruluk (Acc) | Keskinlik (Pre) | Mühendislik Değerlendirmesi |
| :--- | :---: | :---: | :--- |
| **ResNet50** | **%97.21** | **%97.75** | 🏆 **Şampiyon:** Derin katmanlarda bilgi kaybını önleyen Residual bağlantılar. |
| **MobileNetV2** | %96.38 | %97.72 | ⚡ **Verimli:** Edge AI ve mobil cihazlar için optimize edilmiş yapı. |
| **EfficientNetB0** | %95.82 | %97.41 | 📈 **Modern:** Parametre sayısı ve performans arasında mükemmel denge. |
| **Scratch CNN** | %79.94 | %92.56 | 🧱 **Temel:** Proje spesifik geliştirilen başlangıç mimarisi. |

## 🚀 Mühendislik Bulguları ve Teknik Detaylar
* **Doku Odaklı Analiz (Texture Focus):** Yapılan hata analizlerinde, modelin nesne formundan ziyade doku ve renk özelliklerine (Color Features) daha fazla ağırlık verdiği gözlemlenmiştir. Özellikle benzer renkteki ürünleri (Örn: Yeşil Elma vs Salatalık) ayırt ederken yüzey dokusunu başarıyla segmente etmektedir.
* **Transfer Learning Gücü:** Hazır ağırlıkların (ImageNet) kullanımı, eğitim süresini %40 optimize ederken, doğruluk oranını %15'in üzerinde artırmıştır.
* **Canlı Demo:** Modeli anlık olarak test etmek için aşağıdaki linki kullanabilirsiniz:
  👉 [Hugging Face Live Demo](https://huggingface.co/spaces/sancos/Fruit_and_Veg._Detection)

## 🛠️ Teknik Kurulum
Gereksinimleri yüklemek ve yerel ortamda çalıştırmak için:

```bash
pip install tensorflow numpy pillow gradio
```
---

<div align="center">
  <br>
  <p><b>Serdar ÖNAL</b></p>
  <p><i>Kıdemli İnşaat Mühendisi & Yapay Zeka Uygulayıcısı - 2026</i></p>
  <br>
 <a href="https://github.com/madsancos">
    <img src="https://img.shields.io/badge/GitHub-100000?style=for-the-badge&logo=github&logoColor=white" alt="GitHub" />
  </a>
  <a href="https://www.linkedin.com/in/serdar%C3%B6nal1981/">
    <img src="https://img.shields.io/badge/LinkedIn-0077B5?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn" />
  </a>
  <a href="https://www.kaggle.com/serdaronal">
    <img src="https://img.shields.io/badge/Kaggle-20BEFF?style=for-the-badge&logo=Kaggle&logoColor=white" alt="Kaggle" />
  </a>
  <br>

</div>
