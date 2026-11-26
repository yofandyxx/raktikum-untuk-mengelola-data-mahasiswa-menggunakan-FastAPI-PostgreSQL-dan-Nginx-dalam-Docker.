
import os
import time
import psycopg2
from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel, Field, field_validator

app = FastAPI(title="Sistem Informasi Data Mahasiswa")

def get_connection():
    for attempt in range(10):
        try:
            return psycopg2.connect(
                host=os.getenv("DB_HOST", "database"),
                database=os.getenv("DB_NAME", "mahasiswa"),
                user=os.getenv("DB_USER", "admin"),
                password=os.getenv("DB_PASSWORD", "rahasia123")
            )
        except psycopg2.OperationalError:
            if attempt == 9:
                raise
            time.sleep(2)

def init_db():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS mahasiswa (
            id SERIAL PRIMARY KEY,
            nama VARCHAR(100) NOT NULL,
            nim VARCHAR(30) UNIQUE NOT NULL,
            jurusan VARCHAR(100) NOT NULL
        )
    """)
    conn.commit()
    cur.close()
    conn.close()

@app.on_event("startup")
def startup():
    init_db()

class Mahasiswa(BaseModel):
    nama: str = Field(..., min_length=1, max_length=100)
    nim: str = Field(..., min_length=1, max_length=30)
    jurusan: str = Field(..., min_length=1, max_length=100)

    @field_validator("nama", "nim", "jurusan")
    @classmethod
    def tidak_boleh_kosong(cls, value: str) -> str:
        value = value.strip()
        if not value:
            raise ValueError("Nilai tidak boleh kosong")
        return value

HTML = '''<!doctype html><html lang="id"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Data Mahasiswa</title><style>
:root{--bg:#071426;--panel:#10233d;--line:#294766;--amber:#f6b73c;--text:#edf4ff;--muted:#9db0c9;--ok:#62d7a0;--bad:#ff7d79}*{box-sizing:border-box}body{margin:0;background:linear-gradient(135deg,#06101f,#112b49);color:var(--text);font:15px system-ui,sans-serif;min-height:100vh}.wrap{max-width:1100px;margin:auto;padding:36px 20px}.top{display:flex;justify-content:space-between;align-items:start;margin-bottom:25px}.eyebrow{color:var(--amber);font-size:12px;font-weight:bold;letter-spacing:.12em;text-transform:uppercase}h1{font-size:42px;margin:5px 0}h2{font-size:18px;margin:0 0 17px}p,label,.hint{color:var(--muted)}.status{border:1px solid var(--line);border-radius:99px;padding:10px 14px;color:var(--muted)}.dot{display:inline-block;width:9px;height:9px;border-radius:50%;background:var(--amber);margin-right:8px}.ok{background:var(--ok)}.bad{background:var(--bad)}.grid{display:grid;grid-template-columns:310px 1fr;gap:20px}.card{background:#10233dee;border:1px solid var(--line);border-radius:16px;padding:22px}.field{margin-bottom:14px}label{display:block;font-size:13px;margin-bottom:5px}input{width:100%;padding:11px;background:#091a30;border:1px solid var(--line);border-radius:8px;color:var(--text);font:inherit}input:focus{outline:2px solid #f6b73c55;border-color:var(--amber)}button{padding:9px 13px;border:0;border-radius:8px;background:var(--amber);color:#192330;font-weight:bold;cursor:pointer}button.secondary{background:transparent;border:1px solid var(--line);color:var(--muted)}.actions{display:flex;gap:8px;margin-top:20px}.feedback{min-height:23px;margin-top:13px}.error{color:var(--bad)}.success{color:var(--ok)}.table-head{display:flex;justify-content:space-between}.count{color:var(--amber);font-size:13px}table{width:100%;border-collapse:collapse}th{text-align:left;color:var(--muted);font-size:12px;padding:10px 8px;border-bottom:1px solid var(--line)}td{padding:12px 8px;border-bottom:1px solid #1c3855}.row-actions{text-align:right;white-space:nowrap}.small{padding:6px 9px;font-size:12px}.empty{text-align:center;color:var(--muted);padding:35px 5px}.hint{font-size:12px;margin-top:10px}@media(max-width:700px){.top{display:block}.status{display:inline-block;margin-top:15px}.grid{grid-template-columns:1fr}h1{font-size:34px}th:nth-child(3),td:nth-child(3){display:none}}
</style></head><body><main class="wrap"><header class="top"><div><div class="eyebrow">Praktikum • Sistem Informasi</div><h1>Data Mahasiswa</h1><p>Kelola data mahasiswa dengan cepat dan teratur.</p></div><div class="status"><i id="dot" class="dot"></i><span id="health">Memeriksa koneksi...</span></div></header><section class="grid"><div class="card"><h2 id="form-title">Tambah mahasiswa</h2><form id="form"><div class="field"><label>Nama lengkap</label><input name="nama" required maxlength="100" placeholder="Contoh: Siti Aminah"></div><div class="field"><label>NIM</label><input name="nim" required maxlength="30" placeholder="Contoh: 2024001"></div><div class="field"><label>Jurusan</label><input name="jurusan" required maxlength="100" placeholder="Contoh: Informatika"></div><div class="actions"><button id="save">Simpan data</button><button id="cancel" type="button" class="secondary" hidden>Batal</button></div></form><div id="feedback" class="feedback"></div><div class="hint">Data disimpan melalui API FastAPI dan database.</div></div><div class="card"><div class="table-head"><h2>Daftar mahasiswa</h2><span id="count" class="count">0 data</span></div><div id="table"><div class="empty">Memuat data...</div></div></div></section></main><script>
let editId=null;const $=s=>document.querySelector(s), esc=v=>String(v).replace(/[&<>\"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','\"':'&quot;',"'":'&#39;'}[c]));async function api(u,o={}){let r=await fetch(u,{headers:{'Content-Type':'application/json'},...o}),b={};try{b=await r.json()}catch{}if(!r.ok)throw Error(b.detail||'Terjadi kesalahan');return b}function msg(t,c=''){let x=$('#feedback');x.textContent=t;x.className='feedback '+c}async function health(){try{await api('/health');$('#health').textContent='Database terhubung';$('#dot').className='dot ok'}catch{$('#health').textContent='Database tidak terhubung';$('#dot').className='dot bad'}}async function load(){try{let a=await api('/mahasiswa');$('#count').textContent=a.length+' data';$('#table').innerHTML=a.length?'<table><thead><tr><th>Nama</th><th>NIM</th><th>Jurusan</th><th>Aksi</th></tr></thead><tbody>'+a.map(s=>`<tr><td>${esc(s.nama)}</td><td>${esc(s.nim)}</td><td>${esc(s.jurusan)}</td><td class="row-actions"><button class="small secondary" onclick="edit(${s.id},${JSON.stringify(s)})">Edit</button> <button class="small secondary" onclick="del(${s.id})">Hapus</button></td></tr>`).join('')+'</tbody></table>':'<div class="empty">Belum ada data mahasiswa.</div>'}catch(e){$('#table').innerHTML='<div class="empty">Gagal memuat data: '+esc(e.message)+'</div>'}}window.edit=(id,s)=>{editId=id;let f=$('#form');f.nama.value=s.nama;f.nim.value=s.nim;f.jurusan.value=s.jurusan;$('#form-title').textContent='Edit mahasiswa';$('#save').textContent='Simpan perubahan';$('#cancel').hidden=false;f.nama.focus()};window.del=async id=>{if(!confirm('Hapus data mahasiswa ini?'))return;try{await api('/mahasiswa/'+id,{method:'DELETE'});msg('Data berhasil dihapus.','success');load()}catch(e){msg(e.message,'error')}};$('#form').onsubmit=async e=>{e.preventDefault();let d=Object.fromEntries(new FormData(e.target));try{await api(editId?'/mahasiswa/'+editId:'/mahasiswa',{method:editId?'PUT':'POST',body:JSON.stringify(d)});msg(editId?'Data berhasil diubah.':'Data berhasil ditambahkan.','success');e.target.reset();editId=null;$('#form-title').textContent='Tambah mahasiswa';$('#save').textContent='Simpan data';$('#cancel').hidden=true;load()}catch(e){msg(e.message,'error')}};$('#cancel').onclick=()=>{ $('#form').reset();editId=null;$('#form-title').textContent='Tambah mahasiswa';$('#save').textContent='Simpan data';$('#cancel').hidden=true;msg('')};health();load();</script></body></html>'''

@app.get("/", response_class=HTMLResponse)
def home():
    return HTML

@app.get("/health")
def health_check():
    """Memastikan aplikasi dan koneksi database benar-benar siap digunakan."""
    conn = None
    try:
        conn = get_connection()
        with conn.cursor() as cur:
            cur.execute("SELECT 1")
        return {"status": "ok", "database": "connected"}
    except psycopg2.Error:
        raise HTTPException(status_code=503, detail="Database belum siap")
    finally:
        if conn:
            conn.close()

@app.get("/mahasiswa")
def tampil_mahasiswa():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT id, nama, nim, jurusan FROM mahasiswa ORDER BY id")
    data = cur.fetchall()
    cur.close()
    conn.close()

    return [
        {"id": row[0], "nama": row[1], "nim": row[2], "jurusan": row[3]}
        for row in data
    ]

@app.post("/mahasiswa")
def tambah_mahasiswa(data: Mahasiswa):
    conn = get_connection()
    cur = conn.cursor()

    try:
        cur.execute(
            "INSERT INTO mahasiswa (nama, nim, jurusan) VALUES (%s, %s, %s) RETURNING id",
            (data.nama, data.nim, data.jurusan)
        )
        mahasiswa_id = cur.fetchone()[0]
        conn.commit()
        return {"pesan": "Data berhasil ditambahkan", "id": mahasiswa_id}
    except psycopg2.IntegrityError:
        conn.rollback()
        raise HTTPException(status_code=409, detail="NIM sudah digunakan")
    finally:
        cur.close()
        conn.close()

@app.put("/mahasiswa/{id}")
def ubah_mahasiswa(id: int, data: Mahasiswa):
    conn = get_connection()
    cur = conn.cursor()

    try:
        cur.execute(
            "UPDATE mahasiswa SET nama=%s, nim=%s, jurusan=%s WHERE id=%s",
            (data.nama, data.nim, data.jurusan, id)
        )
        jumlah = cur.rowcount
        conn.commit()
    except psycopg2.IntegrityError:
        conn.rollback()
        raise HTTPException(status_code=409, detail="NIM sudah digunakan")
    finally:
        cur.close()
        conn.close()

    if jumlah == 0:
        raise HTTPException(status_code=404, detail="Mahasiswa tidak ditemukan")

    return {"pesan": "Data berhasil diubah"}

@app.delete("/mahasiswa/{id}")
def hapus_mahasiswa(id: int):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("DELETE FROM mahasiswa WHERE id=%s", (id,))
    conn.commit()
    jumlah = cur.rowcount
    cur.close()
    conn.close()

    if jumlah == 0:
        raise HTTPException(status_code=404, detail="Mahasiswa tidak ditemukan")

    return {"pesan": "Data berhasil dihapus"}
