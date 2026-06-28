# 🏗️ Crane Maintenance Dashboard

Dashboard interaktif untuk monitoring dan analisis data maintenance Heavy Crane (HC-01 s/d HC-05) berbasis Streamlit.

![Python](https://img.shields.io/badge/Python-3.9%2B-blue?logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-1.35%2B-red?logo=streamlit)
![Plotly](https://img.shields.io/badge/Plotly-5.18%2B-3F4F75?logo=plotly)

---

## ✨ Fitur Utama

- **📊 Overview & Tren** — KPI cards, tren breakdown bulanan, distribusi per crane & kategori
- **🔧 Analisis Breakdown** — Heatmap, top komponen rusak, log detail dengan filter & pencarian
- **📈 OEE & Produksi** — Gauge OEE, tren Availability/Performance/Quality, korelasi biaya vs OEE
- **🗄️ Spare Parts & MTBF** — Status stok, alert kritis, chart MTBF/MTTR per crane
- **⚠️ Smart Alerts** — Notifikasi otomatis untuk stok kritis dan pending repairs

---

## 🚀 Cara Menjalankan Lokal

### 1. Clone Repository
```bash
git clone https://github.com/USERNAME/crane-maintenance-dashboard.git
cd crane-maintenance-dashboard
```

### 2. Buat Virtual Environment (opsional tapi disarankan)
```bash
python -m venv venv
# Windows
venv\Scripts\activate
# Mac/Linux
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Jalankan Aplikasi
```bash
streamlit run app.py
```

Buka browser di `http://localhost:8501`

---

## ☁️ Deploy ke Streamlit Cloud

1. Push semua file ke GitHub (termasuk `data_maintenance_dashboard.xlsx`)
2. Buka [share.streamlit.io](https://share.streamlit.io)
3. Klik **New app** → pilih repository ini
4. Main file path: `app.py`
5. Klik **Deploy!**

---

## 📁 Struktur File

```
crane-maintenance-dashboard/
├── app.py                          # Aplikasi Streamlit utama
├── data_maintenance_dashboard.xlsx # Data sumber (4 sheet)
├── requirements.txt                # Dependencies Python
├── .streamlit/
│   └── config.toml                 # Konfigurasi tema dark mode
└── README.md                       # Dokumentasi ini
```

---

## 📊 Struktur Data

File Excel berisi 4 sheet:

| Sheet | Isi |
|---|---|
| `Breakdown Log` | 120 record breakdown (ID, tanggal, crane, kategori, komponen, severity, downtime, biaya, status) |
| `OEE & Produksi` | Data OEE bulanan (Availability, Performance, Quality, produksi, biaya maintenance) |
| `Spare Parts` | 20 spare part (stok, harga, supplier, lead time, status stok) |
| `MTBF & MTTR` | Ringkasan keandalan per crane |

---

## 🛠️ Tech Stack

- **[Streamlit](https://streamlit.io/)** — Framework web app
- **[Pandas](https://pandas.pydata.org/)** — Pengolahan data
- **[Plotly](https://plotly.com/)** — Visualisasi interaktif
- **[OpenPyXL](https://openpyxl.readthedocs.io/)** — Membaca file Excel

---

## 📝 Lisensi

MIT License — bebas digunakan dan dimodifikasi.
