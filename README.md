<div align="center">

# 🎓 Sistem Informasi Data Mahasiswa

**Aplikasi pengelolaan data mahasiswa berbasis FastAPI, PostgreSQL, dan Nginx.**

![Python](https://img.shields.io/badge/Python-3.12-3776AB?style=for-the-badge&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-0.115-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-16-4169E1?style=for-the-badge&logo=postgresql&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-Compose-2496ED?style=for-the-badge&logo=docker&logoColor=white)

</div>

> 📚 Proyek praktikum untuk mengelola data mahasiswa secara sederhana melalui
> dashboard web dan REST API yang berjalan di dalam Docker.

## 📑 Daftar Isi

- [✨ Fitur](#-fitur)
- [🛠️ Teknologi](#️-teknologi)
- [📁 Struktur Proyek](#-struktur-proyek)
- [🚀 Menjalankan Aplikasi](#-menjalankan-aplikasi)
- [🧪 Pengujian](#-pengujian)
- [🔌 Endpoint API](#-endpoint-api)
- [🐳 Perintah Docker](#-perintah-docker)
- [🩺 Troubleshooting](#-troubleshooting)

## ✨ Fitur

- 📊 Dashboard web untuk melihat data mahasiswa.
- ➕ Menambah, mengubah, dan menghapus data mahasiswa.
- ✅ Validasi data dan NIM unik.
- ❤️ Pemeriksaan koneksi melalui endpoint `/health`.
- 💾 Penyimpanan permanen menggunakan volume PostgreSQL.

## 🛠️ Teknologi

- Python 3.12 dan FastAPI
- PostgreSQL 16
- Nginx Alpine
- Docker Compose

## 📁 Struktur Proyek

```text
proyek-manajemen-sumberdaya/
├── backend/           # FastAPI, Dockerfile, dan dependensi
├── load-test/         # Skrip pengujian API
├── nginx/             # Konfigurasi reverse proxy
├── docker-compose.yml
└── README.md
```

## 📋 Prasyarat

Pasang Docker Desktop yang sudah menyertakan Docker Compose. Periksa instalasi
dengan perintah berikut:

```bash
# Menampilkan versi Docker Engine/CLI
docker --version

# Menampilkan versi Docker Compose
docker compose version
```

Jika kedua perintah menampilkan nomor versi, prasyarat sudah terpenuhi.

## 🚀 Menjalankan Aplikasi

Jalankan dari folder `proyek-manajemen-sumberdaya`:

```bash
# Membangun image, membuat container, lalu menjalankannya di background
docker compose up --build -d
```

Keterangan opsi:

- `up`: membuat dan menjalankan service pada `docker-compose.yml`.
- `--build`: membangun ulang image setelah kode atau dependensi berubah.
- `-d`: menjalankan container di background (detached mode).

Buka dashboard pada:

```text
http://localhost:8080/
```

Port `8080` digunakan karena port `80` sering dipakai Apache/XAMPP di Windows.

## 🧪 Pengujian

Pemeriksaan aplikasi dan database:

```text
http://localhost:8080/health
```

Respons yang diharapkan:

```json
{"status":"ok","database":"connected"}
```

Dengan Bash atau Git Bash, jalankan pengujian tambah dan baca data:

```bash
# Menjalankan skrip pengujian API dari folder utama proyek
bash load-test/test.sh
```

Skrip ini mengirim request ke API untuk menguji proses penambahan dan
pembacaan data mahasiswa.

Pengujian PowerShell:

```powershell
# Memeriksa status aplikasi dan koneksi database
Invoke-RestMethod http://localhost:8080/health

# Mengambil seluruh data mahasiswa
Invoke-RestMethod http://localhost:8080/mahasiswa
```

`Invoke-RestMethod` mengirim request HTTP dan mengubah respons JSON menjadi
objek yang dapat dibaca PowerShell.

## 🔌 Endpoint API

| Method | Endpoint | Keterangan |
|:---:|---|---|
| `GET` | `/` | Dashboard web |
| `GET` | `/health` | Memeriksa aplikasi dan database |
| `GET` | `/mahasiswa` | Menampilkan seluruh mahasiswa |
| `POST` | `/mahasiswa` | Menambahkan mahasiswa |
| `PUT` | `/mahasiswa/{id}` | Mengubah mahasiswa |
| `DELETE` | `/mahasiswa/{id}` | Menghapus mahasiswa |

Format data mahasiswa:

```json
{
  "nama": "Budi Santoso",
  "nim": "23123456",
  "jurusan": "Teknik Informatika"
}
```

NIM harus unik. NIM duplikat menghasilkan respons `409`.

## 🐳 Perintah Docker

```bash
# Menampilkan status container
docker compose ps

# Menampilkan log backend dan database
docker compose logs backend database

# Menghentikan aplikasi tanpa menghapus volume database
docker compose down

# Menjalankan kembali aplikasi tanpa membangun ulang image
docker compose up -d
```

Perintah tambahan:

```bash
# Mengikuti log backend secara langsung sampai dihentikan dengan Ctrl+C
docker compose logs -f backend

# Menghentikan container tanpa menghapus container atau volume
docker compose stop
```

Gunakan `docker compose down -v` hanya jika ingin menghapus volume dan seluruh
data database lokal. Perintah ini bersifat destruktif terhadap data.

Data tersimpan pada volume `data-mahasiswa`, sehingga tetap ada setelah container dihentikan.

## 🩺 Troubleshooting

Jika muncul halaman Apache atau `Not Found`, gunakan `http://localhost:8080/`, bukan `http://localhost/`.

Jika backend belum sehat, periksa:

```bash
# Memastikan status semua service
docker compose ps

# Mencari pesan error pada backend dan database
docker compose logs backend database
```

Password database pada `docker-compose.yml` hanya untuk praktikum lokal dan tidak boleh digunakan langsung di produksi.
