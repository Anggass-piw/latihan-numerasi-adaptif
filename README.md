# latihan-numerasi-adaptif

Latihan numerasi adaptif berbasis IRT 1PL: estimasi kemampuan EAP, pemilihan soal dengan informasi Fisher maksimum, pelacakan sesi, dan API Flask/CLI demo.

## Struktur Proyek

```
latihan-numerasi-adaptif/
├── .gitignore
├── app.py
├── requirements.txt
├── data/
│   ├── question_bank.json
├── src/
│   ├── irt_model.py
│   ├── next_question.py
│   ├── session_tracker.py
```

## Cara Menjalankan

```bash
pip install -r requirements.txt
python app.py  # demo sesi adaptif
python app.py --serve  # API di http://localhost:5000
```

Bank soal ada di `data/question_bank.json`.

## Catatan Data

Data di folder `data/` adalah data sintetis/contoh yang dihasilkan dengan seed tetap
agar proyek dapat dijalankan langsung. Ganti dengan data asli (BMKG, BPS, OpenStreetMap,
dsb.) dengan skema kolom yang sama.

## Lisensi

MIT
