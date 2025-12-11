# Simple AI Customer Support Chatbot

Proyek ini adalah contoh sederhana dari **AI Automation**, yaitu sistem chatbot yang dapat memberikan respons otomatis berdasarkan pertanyaan pengguna. Chatbot ini bekerja menggunakan pendekatan *sentence similarity* untuk mencocokkan input user dengan knowledge base internal, kemudian memberikan jawaban yang paling relevan.

Proyek ini terdiri dari:
- API chatbot berbasis **Flask**
- Model embedding **SentenceTransformer**
- Antarmuka demo sederhana menggunakan **HTML + JavaScript**

---

## 🚀 Fitur Utama
- Menerima input pertanyaan dari pengguna
- Menghitung kesamaan kalimat menggunakan SentenceTransformer
- Mencocokkan pertanyaan dengan knowledge base
- Memberikan respons otomatis
- Respons fallback jika pertanyaan tidak dikenali
- Interface HTML sederhana untuk demo / testing

---

## 🧠 Teknologi yang Digunakan
- **Python 3.x**
- **Flask** (REST API)
- **Sentence Transformers** (Model: `all-MiniLM-L6-v2`)
- **Torch**
- **HTML + JavaScript**

---

## 📁 Struktur Folder
```
chatbot_demo/
│
├── app.py               # Backend Flask (Chatbot API)
├── index.html           # Frontend demo (UI)
├── requirements.txt     # Dependencies
└── README.md            # Dokumentasi proyek
```

---

## 📌 Cara Menjalankan Chatbot

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Jalankan server Flask
```bash
python app.py
```

Server akan berjalan di:
```
http://127.0.0.1:5000/chat
```

### 3. Buka antarmuka HTML
Buka file **index.html** di browser.  
Masukkan pertanyaan → klik **Kirim** → chatbot menampilkan respons.

---

## 🧪 Contoh Pertanyaan
| Pertanyaan | Respons |
|-----------|----------|
| Jam kerja berapa? | Jam operasional kami adalah 09.00–17.00 WIB. |
| Lokasi kantor di mana? | Kantor kami berada di Menara Prima, Mega Kuningan, Jakarta Selatan. |
| Apa itu AI Automation? | AI Automation mencakup pembuatan chatbot, workflow automation, dan integrasi AI. |
| Program magang berapa lama? | Program magang berlangsung selama 3 bulan dengan sistem full WFO. |

---

## 🖼 Screenshot Demo
Silakan tambahkan screenshot hasil penggunaan chatbot di bagian ini.  
Contoh yang bisa ditampilkan:
- Tampilan interface HTML
- Hasil respons chatbot
- Terminal saat server Flask berjalan

---

## 📚 Catatan Tambahan
Proyek ini dirancang sebagai **contoh portofolio AI Automation Intern**.  
Meskipun sederhana, proyek ini menunjukkan kemampuan penting seperti:
- Natural Language Processing (NLP)
- Automasi respons berbasis AI
- Integrasi AI ke API backend
- Pembuatan antarmuka demo untuk end-user

---

## ✨ Penutup
Proyek ini dapat dikembangkan lebih lanjut ke arah:
- Integrasi database
- Penambahan intent & entity recognition
- Chatbot training berbasis dataset
- Integrasi ke aplikasi WhatsApp/Telegram/Web

Jika Anda ingin melihat pengembangan lanjutan, silakan hubungi saya melalui kontak pada CV.
