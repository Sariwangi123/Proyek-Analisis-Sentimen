# Proyek Analisis Sentimen

## Deskripsi

Project ini merupakan submission kelas Machine Learning / Analisis Sentimen Dicoding.

Tujuan project ini adalah membangun model Machine Learning yang mampu melakukan klasifikasi sentimen terhadap data hasil scraping secara mandiri.

---

# ✅ Checklist Submission

| No | Checklist | Status |
|----|-----------|:------:|
| 1 | Data merupakan hasil scraping secara mandiri | ✅ |
| 2 | Melakukan tahapan ekstraksi fitur dan pelabelan data | ⏳ |
| 3 | Menggunakan algoritma pelatihan Machine Learning | ☐ |
| 4 | Akurasi testing set minimal mencapai **85%** | ☐ |

---

# 🔄 Workflow Project

```text
Scraping Data
      │
      ▼
Data Understanding
      │
      ▼
Data Cleaning
      │
      ▼
Text Preprocessing
      │
      ▼
Feature Extraction
      │
      ▼
Data Labeling
      │
      ▼
Training Machine Learning
      │
      ▼
Model Evaluation
      │
      ▼
Model Prediction
```

---

# Struktur Folder

```
Proyek Analisis Sentimen
│
├── .venv
├── data
│   ├── raw
│   └── processed
├── notebook
├── model
├── output
├── requirements.txt
├── README.md
└── .gitignore
```

---

# Library

- pandas
- numpy
- matplotlib
- seaborn
- scikit-learn
- nltk
- sastrawi
- wordcloud
- jupyter
- ipykernel

---

# Target

- Accuracy ≥ 85%
- Model dapat melakukan prediksi sentimen
- Notebook dapat dijalankan tanpa error

# 🚀 Cara Menjalankan Project

### 1. Aktifkan Virtual Environment

Windows PowerShell

```powershell
.\.venv\Scripts\Activate.ps1
```

Windows CMD

```cmd
.\.venv\Scripts\activate
```

---

### 2. Install Library

```bash
pip install -r requirements.txt
```

---

### 3. Jalankan Jupyter Notebook

```bash
jupyter notebook
```

atau buka file **.ipynb** langsung melalui Visual Studio Code.

---

# 📝 Catatan

Project ini dikembangkan menggunakan:

- Visual Studio Code
- Python 3.x
- Virtual Environment (`.venv`)
- Jupyter Notebook
- Machine Learning dengan Scikit-learn