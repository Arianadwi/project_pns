import streamlit as st
import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression

# =====================================
# CONFIG PAGE
# =====================================
st.set_page_config(
    page_title="Pink Profit Digital Twin",
    page_icon="🎀",
    layout="wide"
)

# =====================================
# CUSTOM CSS
# =====================================
st.markdown("""
<style>

/* Background utama */
.stApp {
    background: linear-gradient(180deg,#ffc1e3,#ffffff);
}

/* Judul */
.main-title {
    text-align: center;
    font-size: 42px;
    font-weight: bold;
    color: #c2185b;
}

.sub-title {
    text-align: center;
    font-size: 18px;
    color: #880e4f;
    margin-bottom: 25px;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg,#ff8ac6,#ffd9ec);
}

/* Metric Card */
[data-testid="metric-container"] {
    background: white;
    border: 2px solid #ff9ecf;
    padding: 20px;
    border-radius: 20px;
    box-shadow: 0px 5px 15px rgba(0,0,0,0.12);
}

/* Judul Metric */
[data-testid="metric-container"] label {
    color: #880e4f !important;
    font-size: 18px !important;
    font-weight: bold !important;
}

/* Angka Utama Metric */
[data-testid="stMetricValue"] {
    color: #d81b60 !important;
    font-size: 34px !important;
    font-weight: 800 !important;
}

/* Delta Metric */
[data-testid="stMetricDelta"] {
    font-size: 18px !important;
    font-weight: bold !important;
}

/* Semua teks */
h1,h2,h3,h4,p {
    color: #4a004a !important;
}

/* Footer */
.footer {
    text-align:center;
    color:#880e4f;
    margin-top:30px;
    font-size:15px;
    font-weight:bold;
}

/* Box informasi */
.custom-box {
    background:white;
    padding:15px;
    border-radius:15px;
    border-left:6px solid #e91e63;
    box-shadow:0px 3px 10px rgba(0,0,0,0.1);
}

</style>
""", unsafe_allow_html=True)

# =====================================
# DATA HISTORIS
# =====================================
X_train = np.array([
    [5, 10],
    [10, 20],
    [15, 5],
    [20, 25],
    [25, 15]
])

y_train = np.array([
    50,
    80,
    110,
    90,
    150
])

# =====================================
# TRAIN MODEL DIGITAL TWIN
# =====================================
model = LinearRegression()
model.fit(X_train, y_train)

# =====================================
# BASELINE
# =====================================
baseline_input = np.array([[10, 10]])
baseline_pred = model.predict(baseline_input)[0]

# =====================================
# FUNGSI WHAT-IF
# =====================================
def run_simulation(new_iklan, new_diskon):
    intervention_input = np.array([[new_iklan, new_diskon]])
    prediction = model.predict(intervention_input)[0]
    delta_y = prediction - baseline_pred
    return prediction, delta_y

# =====================================
# HEADER
# =====================================
st.markdown("""
<div class='main-title'>
🎀Simulator Kebijakan Keuntungan Toko🎀
</div>

<div class='sub-title'>
Dashboard Simulasi What-If untuk Prediksi Keuntungan Toko
</div>
""", unsafe_allow_html=True)

# =====================================
# SIDEBAR
# =====================================
st.sidebar.header("🎛 Tuas Kebijakan")

iklan = st.sidebar.slider(
    "📢 Anggaran Iklan (Juta)",
    min_value=0,
    max_value=50,
    value=10
)

diskon = st.sidebar.slider(
    "🏷 Besaran Diskon (%)",
    min_value=0,
    max_value=50,
    value=10
)

# =====================================
# SIMULASI
# =====================================
hasil_pred, delta = run_simulation(iklan, diskon)

# =====================================
# STATUS
# =====================================
if delta > 0:
    st.success("📈 Keuntungan Diprediksi Meningkat")
elif delta < 0:
    st.error("📉 Keuntungan Diprediksi Menurun")
else:
    st.info("➖ Tidak Ada Perubahan dari Baseline")

# =====================================
# METRIC
# =====================================
col1, col2 = st.columns(2)

with col1:
    st.metric(
        label="💰 Prediksi Keuntungan",
        value=f"Rp {hasil_pred:.2f} Juta",
        delta=f"{delta:.2f} Juta"
    )

with col2:
    st.metric(
        label="🎯 Baseline",
        value=f"Rp {baseline_pred:.2f} Juta"
    )

st.markdown("---")

# =====================================
# SMART BUSINESS INSIGHT
# =====================================

growth = (delta / baseline_pred) * 100

st.markdown(f"""
<div style="
background:linear-gradient(135deg,#ff69b4,#ffe6f2);
padding:25px;
border-radius:20px;
text-align:center;
box-shadow:0px 5px 15px rgba(0,0,0,0.1);
margin-bottom:20px;
">

<h2 style="color:#880e4f;">
🎀 Ringkasan Analisis
</h2>

<p style="font-size:18px;color:#5a005a;">
Dengan iklan <b>{iklan} juta</b> dan diskon
<b>{diskon}%</b>, keuntungan diprediksi mencapai
<b>Rp {hasil_pred:.2f} juta</b>.
</p>

</div>
""", unsafe_allow_html=True)

# =====================================
# INDEKS PERFORMA
# =====================================
st.subheader("Indeks Performa Keuntungan")

persentase = min(max(int((hasil_pred / 200) * 100), 0), 100)

st.progress(persentase)

st.write(f"Skor Keuntungan Saat Ini : **{persentase}%**")

# =====================================
# Indikator Kesehatan Bisnis
# =====================================

st.subheader("Indikator Kesehatan Bisnis")

if persentase >= 80:
    st.success("🟢 Kinerja Bisnis Sangat Baik")
elif persentase >= 60:
    st.warning("🟡 Kinerja Bisnis Baik")
else:
    st.error("🔴 Kinerja Bisnis Perlu Ditingkatkan")

# =====================================
# VISUALISASI BAR
# =====================================
st.subheader("📊 Perbandingan Baseline vs Intervensi")

data_plot = pd.DataFrame({
    "Skenario": ["Baseline", "Intervensi"],
    "Keuntungan": [baseline_pred, hasil_pred]
})

st.bar_chart(data_plot.set_index("Skenario"))

# =====================================
# POTENSI KEUNTUNGAN
# =====================================
st.subheader("Tingkat Potensi Keuntungan")

if hasil_pred >= 120:
    st.markdown(f"""
    <div style="
    background:linear-gradient(135deg,#ff69b4,#ffd6eb);
    padding:30px;
    border-radius:25px;
    text-align:center;
    box-shadow:0px 8px 20px rgba(255,105,180,0.3);
    border:2px solid white;
    margin-bottom:15px;
    ">

    <h1 style="color:#880e4f;">
    🏆 Penghargaan Strategi Terbaik 🏆
    </h1>

    <h3 style="color:#5a005a;">
    Prediksi Keuntungan
    Rp {hasil_pred:.2f} Juta
    </h3>

    <p style="font-size:18px;color:#5a005a;">
    Strategi iklan dan diskon yang dipilih menghasilkan
    performa bisnis terbaik.
    </p>

    </div>
    """, unsafe_allow_html=True)

elif hasil_pred >= 80:
    st.warning("✨ Potensi Keuntungan Menengah")

else:
    st.error("⚠ Potensi Keuntungan Rendah")

# =====================================
# PROFIT RATING
# =====================================

st.subheader("Profit Rating")

if hasil_pred >= 140:
    st.success("👑 Diamond Level")
elif hasil_pred >= 120:
    st.success("🏆 Gold Level")
elif hasil_pred >= 80:
    st.warning("🥈 Silver Level")
else:
    st.error("🥉 Bronze Level")

# =====================================
# RATING BINTANG
# =====================================

st.subheader("Rating Strategi")

if hasil_pred >= 140:
    st.markdown("## ⭐⭐⭐⭐⭐")
elif hasil_pred >= 120:
    st.markdown("## ⭐⭐⭐⭐")
elif hasil_pred >= 80:
    st.markdown("## ⭐⭐⭐")
else:
    st.markdown("## ⭐⭐")

# =====================================
# ANALISIS SENSITIVITAS
# =====================================
st.subheader("📈 Analisis Sensitivitas Iklan")

test_iklan = [5, 10, 15, 20, 25]

test_result = [
    model.predict([[i, diskon]])[0]
    for i in test_iklan
]

sens_df = pd.DataFrame({
    "Iklan": test_iklan,
    "Keuntungan": test_result
})

st.line_chart(sens_df.set_index("Iklan"))

# =====================================
# AI RECOMMENDATION
# =====================================

if hasil_pred >= 120:
    st.success("""
    Strategi yang dipilih sangat optimal. 
    Sistem merekomendasikan skenario ini karena memberikan prediksi keuntungan yang tinggi.
    """)

elif hasil_pred >= 80:
    st.warning("""
    Strategi cukup baik, namun masih dapat
    ditingkatkan dengan optimasi iklan dan diskon.
    """)

else:
    st.error("""
    Strategi kurang optimal.
    Disarankan meningkatkan promosi atau
    menyesuaikan kebijakan diskon.
    """)

# =====================================
# INTERPRETASI OTOMATIS
# =====================================
st.subheader("📝 Interpretasi Hasil")

st.markdown(f"""
<div class='custom-box'>

📢 Anggaran iklan yang dipilih sebesar <b>{iklan} juta</b><br><br>

🏷 Diskon yang diberikan sebesar <b>{diskon}%</b><br><br>

💰 Sistem memprediksi keuntungan sebesar
<b>Rp {hasil_pred:.2f} juta</b>.<br><br>

📊 Dibandingkan kondisi baseline,
terjadi perubahan sebesar
<b>{delta:.2f} juta</b>.

</div>
""", unsafe_allow_html=True)

# =====================================
# FOOTER
# =====================================
st.markdown("""
<hr>

<div class='footer'>
Mata Kuliah Pemodelan & Simulasi <br>
By Ariana Dwi Herlinawati <br>
</div>
""", unsafe_allow_html=True)