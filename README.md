# AI Translator (Frontend + Flask Proxy)

Proyek ini memisahkan **frontend** (HTML/JS) dan **backend proxy** (Flask) agar **API key Hugging Face** tidak disimpan di kode publik (menghindari Secret Scanning GitHub).

## Fitur
- Terjemahan Indonesia ➜ Inggris dan Inggris ➜ Indonesia
- Endpoint backend: `POST /translate`
- Aman: API key diletakkan di server via **environment variable**

## Struktur
```
ai-translator-proxy/
├─ server.py
├─ requirements.txt
├─ Procfile
├─ .env.example
└─ static/
   ├─ index.html
   ├─ style.css
   └─ script.js
```

## Menjalankan Lokal
1. Python 3.9+
2. Buat virtual env & install deps:
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # Windows: .venv\Scripts\activate
   pip install -r requirements.txt
   ```
3. Salin `.env.example` ke `.env` dan isi:
   ```env
   HF_API_KEY=hf_xxx_your_token_here
   PORT=8000
   ```
4. Jalankan:
   ```bash
   python server.py
   # buka http://localhost:8000
   ```

## Deploy ke Render/Heroku
- **Render**: buat Web Service, repo ini, runtime Python, set **Environment Variable** `HF_API_KEY`, start command: `gunicorn server:app`
- **Heroku**:
  ```bash
  heroku create
  heroku config:set HF_API_KEY=hf_xxx_your_token_here
  git push heroku main
  heroku open
  ```

## Menggunakan Dari Frontend
Frontend memanggil `/translate` dengan body JSON:
```json
{ "text": "Selamat pagi", "direction": "id-en" }
```
Respon:
```json
{ "translation": "Good morning", "model": "Helsinki-NLP/opus-mt-id-en" }
```

## Catatan
- Jangan pernah commit nilai `HF_API_KEY` ke repo publik.
- Jika pernah terlanjur, **revoke** token lama di Hugging Face dan buat baru.
