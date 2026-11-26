#!/usr/bin/env bash
set -euo pipefail

BASE_URL="${BASE_URL:-http://localhost:8080}"
NIM="${NIM:-PRAKTIKUM-$(date +%s)}"

echo "[1/4] Memeriksa aplikasi dan database"
curl --fail --silent "$BASE_URL/health"
echo

echo "[2/4] Menambahkan data mahasiswa"
curl --fail --silent --request POST "$BASE_URL/mahasiswa" \
  --header 'Content-Type: application/json' \
  --data "{\"nama\":\"Mahasiswa Praktikum\",\"nim\":\"$NIM\",\"jurusan\":\"Teknik Informatika\"}"
echo

echo "[3/4] Membaca data mahasiswa"
curl --fail --silent "$BASE_URL/mahasiswa"
echo

echo "[4/4] Selesai: data berhasil dikirim dan dibaca kembali. NIM=$NIM"
