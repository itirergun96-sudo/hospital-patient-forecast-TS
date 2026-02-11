import streamlit as st
import pandas as pd
import joblib

# Model yükle
model = joblib.load("prophet_model.pkl")

# Başlık
st.title("🏥 Hospital Patient Forecast App")

st.markdown("""
Bu uygulama geçmiş hasta verilerine dayanarak
gelecek günlerde beklenen acil servis yoğunluğunu tahmin eder.
""")

# Kullanıcıdan gün sayısı al
days = st.slider("Kaç gün ileri tahmin yapılsın?", 1, 30, 7)

# Tahmin üret
future = model.make_future_dataframe(periods=days)
forecast = model.predict(future)

# Sonuç tablosu
st.subheader("Tahmin Sonuçları")

result = forecast[["ds", "yhat"]].tail(days)
result.columns = ["Tarih", "Tahmini Hasta Sayısı"]

st.info("""
📌 Açıklama:

- **Tarih**: Tahmin yapılan gün
- **Tahmini Hasta Sayısı**: O gün beklenen hasta yoğunluğu
""")

st.dataframe(result)

# Grafik
st.subheader("Hasta Yoğunluğu Tahmin Grafiği")

chart_data = forecast[["ds", "yhat"]].tail(days)
st.line_chart(chart_data.set_index("ds"))


