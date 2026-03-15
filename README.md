# CRUD Dasar dengan FastAPI & SQLAlchemy
# Bismillah Ghaniyyu (H071241057)

Proyek ini adalah implementasi API sederhana untuk memenuhi tugas Hands-on CRUD Dasar. Sistem ini dibangun menggunakan **FastAPI**, **SQLAlchemy** sebagai ORM, dan **SQLite** sebagai database.

## 🚀 Fitur Utama

* **GET `/items/**`: Mengambil seluruh daftar item dari database.
* **GET `/items/{id}**`: Mengambil detail item spesifik berdasarkan ID.
* **Pydantic Validation**: Menggunakan skema Pydantic untuk memastikan output data konsisten dan tervalidasi.
* **Automatic Documentation**: Dilengkapi dengan Swagger UI untuk pengujian API secara interaktif.

## 🛠️ Teknologi yang Digunakan

* **Bahasa:** Python
* **Framework:** FastAPI
* **Database:** SQLite
* **ORM:** SQLAlchemy
* **Validation:** Pydantic
* **Server:** Uvicorn

## 📋 Cara Menjalankan Proyek

### 1. Persiapan

Pastikan kamu sudah menginstal library yang diperlukan:

```bash
pip install fastapi uvicorn sqlalchemy

```

### 2. Menjalankan Server

Jalankan perintah berikut di terminal:

```bash
python -m uvicorn main:app --reload

```

*Catatan: Ganti `main` dengan nama file Python kamu jika berbeda.*

### 3. Mengakses API

* **Swagger UI (Dokumentasi):** [http://127.0.0.1:8000/docs](https://www.google.com/search?q=http://127.0.0.1:8000/docs)
* **API Root:** [http://127.0.0.1:8000/items/](https://www.google.com/search?q=http://127.0.0.1:8000/items/)

## 📂 Struktur Proyek

* `main.py` - Kode utama aplikasi (Database config, Models, Schemas, & Endpoints).
* `seed.py` - Script opsional untuk mengisi data awal ke database.
* `test.db` - File database SQLite (dibuat otomatis saat pertama kali dijalankan).
