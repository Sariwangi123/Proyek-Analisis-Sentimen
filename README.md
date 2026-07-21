# Proyek Analisis Sentimen

## Deskripsi

Project ini merupakan submission kelas Machine Learning / Analisis Sentimen Dicoding.

Tujuan project ini adalah membangun model Machine Learning yang mampu melakukan klasifikasi sentimen terhadap data hasil scraping secara mandiri.

---

# ✅ Checklist Submission

| No | Checklist | Status |
|----|-----------|:------:|
| 1 | Data merupakan hasil scraping secara mandiri | ✅ |
| 2 | Melakukan tahapan ekstraksi fitur dan pelabelan data | ✅ |
| 3 | Menggunakan algoritma pelatihan Machine Learning | ✅ |
| 4 | Akurasi testing set minimal mencapai **85%** | ✅ |
| 5 | IndoBERT mencapai target minimal **92%** | ✅ |
| 6 | Terdapat inference/testing dengan output kelas kategorikal | ✅ |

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

# Hasil Model

| Model | Target | Akurasi | Status |
|-------|--------|---------|:------:|
| RF TF-IDF | ≥85% | 90.54% | ✅ |
| RF CountVectorizer | ≥85% | 90.06% | ✅ |
| Naive Bayes | ≥85% | 86.02% | ✅ |
| IndoBERT E2 | ≥92% | 92.42% | ✅ |

---

# Struktur Folder

```
Proyek Analisis Sentimen
│
├── data
│   ├── raw
│   │   └── dataset_ulasan_whatsapp.csv
│   └── processed
├── notebook
│   └── Analisis_Sentimen_V4.ipynb
├── model
├── output
├── scraping_google_play.py
├── Inference_Sentimen.ipynb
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
- google-play-scraper
- torch
- transformers
- datasets
- accelerate
- jupyter
- ipykernel

---

# Target

- Model klasik mencapai accuracy ≥ 85%
- IndoBERT mencapai accuracy ≥ 92%
- Model dapat melakukan prediksi sentimen
- Notebook dapat dijalankan tanpa error
- Output inference menghasilkan kelas kategorikal: Negatif, Netral, Positif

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

# File Submission

File yang disiapkan untuk submission:

```text
Analisis_Sentimen_V4.ipynb
Inference_Sentimen.ipynb
scraping_google_play.py
requirements.txt
dataset_ulasan_whatsapp.csv
```

File lokal seperti `.venv`, `.venv-indobert-gpu`, `model`, `tools`, dan script eksperimen tambahan tidak perlu dikirim.

---

# 📝 Catatan

Project ini dikembangkan menggunakan:

- Visual Studio Code
- Python 3.x
- Virtual Environment (`.venv`)
- Jupyter Notebook
- Machine Learning dengan Scikit-learn
- IndoBERT dengan PyTorch dan Transformers
