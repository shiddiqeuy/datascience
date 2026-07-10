# Data Science Project

## Daftar Aplikasi

| Aplikasi | Version | Folder |
|----------|---------|--------|
| Mass Excel to CSV Converter | 1.0.0 | `MassExceltoCsvConverterApp/` |

---

## XLS to CSV Converter

A simple web tool to upload multiple Excel files (`.xls` / `.xlsx`) and convert them all to CSV format in one go. The converted files are bundled into a single ZIP archive for easy download.

Kenapa saya buat ini? Karena saya males pake jasa converter XLS to CSV online dan males kalau harus convert satu-satu. Saya buat ini karena saya butuh untuk mengolah data.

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
