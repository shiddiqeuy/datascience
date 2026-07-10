# Data Science Project

## Daftar Aplikasi

| Aplikasi | Version | Folder |
|----------|---------|--------|
| Mass Excel to CSV Converter | 1.0.0 | `MassExceltoCsvConverterApp/` |

---

Menurut saya, justru ini cerita yang jauh lebih kuat daripada sekadar "saya bikin converter XLS ke CSV". Yang kamu bangun sebenarnya adalah sebuah **Personal AI Operating System**.

Converter XLS → CSV itu bukan tujuan akhir, tapi **fondasi pertama** dari workflow AI yang ingin kamu miliki.

---

# Ide Besar

## Saya Tidak Ingin Bergantung pada Tools Online.

**Saya ingin membangun AI Toolkit saya sendiri.**

Semua tool dibuat berdasarkan kebutuhan workflow harian, bukan mengikuti tren.

---

## Kenapa saya membuat Mass Excel to CSV Converter?

Karena saya sering menemukan kendala sederhana yang menghambat proses analisis.

NotebookLM sangat bagus untuk memahami konteks dokumen.

Tetapi...

❌ NotebookLM belum dapat membaca file Excel (.xls/.xlsx).

Akhirnya setiap hari saya harus:

* buka Excel
* Save As CSV
* ulangi satu-persatu
* upload lagi

Kalau ada 50 file?

Kalau ada 300 file?

Kalau ada 1.000 file?

Pekerjaan yang seharusnya 5 detik berubah menjadi pekerjaan administratif.

Maka saya memilih membuat aplikasinya sendiri.

---

# Workflow yang ingin saya bangun

```text
Data Mentah
        │
        ▼
Mass XLS → CSV Converter
        │
        ▼
NotebookLM
(Mencari pattern, insight, konteks)
        │
        ▼
Claude
(Reasoning & Logic)
        │
        ▼
Obsidian Vault
(Knowledge Base permanen)
        │
        ▼
Reusable Knowledge
```

---

# Filosofi Project

Saya tidak ingin AI menggantikan cara berpikir.

Saya ingin AI mempercepat proses berpikir.

Karena itu saya mulai membangun aplikasi kecil yang menghilangkan pekerjaan repetitif.

Sedikit demi sedikit.

Sampai akhirnya seluruh workflow saya dapat berjalan otomatis.

---

# Vision

Hari ini saya membuat

✓ XLS → CSV Converter

Besok mungkin

✓ PDF Cleaner

✓ CSV Merger

✓ Folder Organizer

✓ AI Dataset Builder

✓ Document Parser

✓ Knowledge Extractor

✓ Prompt Generator

✓ Markdown Generator

✓ Obsidian Publisher

Semuanya dibuat sesuai kebutuhan sendiri.

---

# Roadmap

## Personal Productivity Toolkit

### Data Processing

✅ Mass XLS to CSV

⬜ CSV Merger

⬜ CSV Cleaner

⬜ Excel Splitter

⬜ Duplicate Remover

---

### AI Preparation

⬜ Markdown Generator

⬜ PDF Cleaner

⬜ OCR Processor

⬜ Dataset Builder

⬜ Prompt Formatter

---

### Knowledge Management

⬜ Obsidian Publisher

⬜ Auto Link Notes

⬜ Vault Backup

⬜ Tag Generator

---

### AI Automation

⬜ NotebookLM Helper

⬜ Claude Prompt Builder

⬜ DeepSeek Workflow

⬜ Ollama Local Agent

---

# Headline Poster

## Membangun AI Toolkit Sendiri

Bukan bergantung pada tools online,
tetapi membangun workflow yang sesuai kebutuhan.

---

atau

## Dari Masalah Kecil,

Lahir Productivity Toolkit.

Mass XLS → CSV hanyalah langkah pertama menuju AI Workflow yang sepenuhnya saya bangun sendiri.

---

# Copywriting

> Saya percaya produktivitas bukan berasal dari memiliki banyak aplikasi, tetapi dari membangun workflow yang tepat.

Project pertama yang saya buat adalah **Mass Excel to CSV Converter**.

Bukan karena convert file itu sulit.

Tetapi karena saya ingin menghilangkan pekerjaan berulang sebelum data masuk ke AI.

Workflow yang saya bangun sederhana:

**Excel → CSV → NotebookLM → Claude → Obsidian**

Setiap aplikasi yang saya buat memiliki satu tujuan: mengurangi pekerjaan manual, menjaga alur berpikir tetap fokus, dan membangun knowledge yang bisa digunakan kembali.

Ini bukan sekadar proyek coding. Ini adalah langkah awal membangun **Personal AI Operating System** yang sepenuhnya saya kendalikan.

---

### Arsitektur

| Komponen | Teknologi |
|----------|-----------|
| Backend  | Python Flask |
| Frontend | HTML + Pico CSS |
| Library  | pandas (baca Excel), openpyxl & xlrd (engine Excel), zipfile (kompresi) |
| Template | Jinja2 (bawaan Flask) |

### Cara run di environment

```powershell
# 1. Aktifkan virtual environment
.\.venv\Scripts\Activate.ps1

# 2. Install dependencies (cukup sekali)
pip install -r requirements.txt

# 3. Jalankan aplikasi
python MassExceltoCsvConverterApp/run.py
```

Open `http://127.0.0.1:5000` di browser, pilih file Excel, lalu klik **Convert to CSV**.

### Kontak

Muhammad Shiddiq Azis — muhammadshiddiqazis@telkomuniversity.ac.id
