# Hospital Emergency Room Forecasting

This project forecasts emergency room patient volume using advanced time series techniques.

## Models Used

- XGBoost (baseline ML model)
- Prophet (time series forecasting)

## Workflow

1. Data loading & cleaning
2. Exploratory data analysis
3. Feature engineering
4. Model training
5. Model evaluation
6. Forecast visualization
7. Model comparison

## Results

XGBoost outperformed Prophet on this dataset, showing better performance in capturing short-term fluctuations.

## Real-World Impact

The system can support hospital capacity planning, staffing optimization, and operational decision-making.

## Installation

```bash
pip install -r requirements.txt
```

## Models

Saved trained models:

- `xgboost_model.pkl`
- `prophet_model.pkl`

## Author

Time series forecasting project for healthcare analytics.

## Live Demo

🚀 HuggingFace üzerinde çalışan canlı uygulama:

👉 [Hospital Forecast App](https://huggingface.co/spaces/abmias/hospital-forecast-app)


--------------------------------------------------------
# Hospital Emergency Room Forecasting
# Hastane Acil Servis Yoğunluk Tahmini

---

## Proje Açıklaması

Bu proje, hastane acil servis hasta yoğunluğunu zaman serisi yöntemleri kullanarak tahmin etmeyi amaçlamaktadır. Amaç, sağlık operasyonlarında karar destek sistemi oluşturabilecek bir tahmin modeli geliştirmektir.

---

## Kullanılan Modeller

- **XGBoost** → Baseline makine öğrenmesi modeli
- **Prophet** → Zaman serisi tahmin modeli

---

## Proje Akışı

1. Veri yükleme ve temizleme
2. Keşifsel veri analizi (EDA)
3. Özellik mühendisliği
4. Model eğitimi
5. Model değerlendirme
6. Tahmin görselleştirme
7. Model karşılaştırması

---

## Sonuçlar

XGBoost modeli, kısa vadeli dalgalanmaları yakalama konusunda Prophet modeline kıyasla daha iyi performans göstermiştir.

---

## Gerçek Hayat Etkisi

Bu sistem şu alanlarda kullanılabilir:

- Personel planlaması
- Hastane kapasite yönetimi
- Bekleme süresi optimizasyonu
- Yoğun günlerin önceden tahmin edilmesi

Bu proje, veri biliminin sağlık sektöründe karar destek sistemi olarak kullanılabileceğini göstermektedir.

---

## Kurulum

```bash
pip install -r requirements.txt
```

---

## Kaydedilen Modeller

- `xgboost_model.pkl`
- `prophet_model.pkl`

---

## Yazar

Sağlık analitiği için zaman serisi tahmin projesi.

## Live Demo

🚀 HuggingFace üzerinde çalışan canlı uygulama:

👉 [Hospital Forecast App](https://huggingface.co/spaces/abmias/hospital-forecast-app)





