# Sistem Informasi Data Mahasiswa

Aplikasi praktikum untuk mengelola data mahasiswa menggunakan FastAPI, PostgreSQL, dan Nginx dalam Docker.

## Fitur

- Dashboard web untuk melihat data mahasiswa.
- Menambah, mengubah, dan menghapus data mahasiswa.
- Validasi data dan NIM unik.
- Pemeriksaan koneksi melalui endpoint `/health`.
- Penyimpanan permanen menggunakan volume PostgreSQL.

## Teknologi

- Python 3.12 dan FastAPI
- PostgreSQL 16
- Nginx Alpine
- Docker Compose

## Struktur proyek

```text
proyek-manajemen-sumberdaya/
├── backend/           # FastAPI, Dockerfile, dan dependensi
├── load-test/         # Skrip pengujian API
├── nginx/             # Konfigurasi reverse proxy
├── docker-compose.yml
└── README.md
```

## Prasyarat

Pasang Docker Desktop dan Docker Compose. Periksa instalasi dengan:

```bash
docker --version
docker compose version
```

## Menjalankan aplikasi

Jalankan dari folder proyek:

```bash
docker compose up --build -d
```

Buka dashboard pada:

```text
http://localhost:8080/
```

Port `8080` digunakan karena port `80` sering dipakai Apache/XAMPP di Windows.

## Pengujian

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
bash load-test/test.sh
```

Pengujian PowerShell:

```powershell
Invoke-RestMethod http://localhost:8080/health
Invoke-RestMethod http://localhost:8080/mahasiswa
```

## Endpoint API

| Method | Endpoint | Keterangan |
|---|---|---|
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

## Perintah Docker penting

```bash
# Melihat status container
docker compose ps

# Melihat log backend dan database
docker compose logs backend database

# Menghentikan aplikasi tanpa menghapus data
docker compose down

# Menjalankan kembali aplikasi
docker compose up -d
```

Data tersimpan pada volume `data-mahasiswa`, sehingga tetap ada setelah container dihentikan.

## Troubleshooting

Jika muncul halaman Apache atau `Not Found`, gunakan `http://localhost:8080/`, bukan `http://localhost/`.

Jika backend belum sehat, periksa:

```bash
docker compose ps
docker compose logs backend database
```

Password database pada `docker-compose.yml` hanya untuk praktikum lokal dan tidak boleh digunakan langsung di produksi.
