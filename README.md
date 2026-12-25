# latihan-numerasi-adaptif

![Language](https://img.shields.io/badge/Language-Python-3776AB?style=flat-square)
![Category](https://img.shields.io/badge/Domain-Pendidikan-3B82F6?style=flat-square)
![Portfolio](https://img.shields.io/badge/Portfolio-Indonesia%20Applied%20Math-0F172A?style=flat-square)

Latihan numerasi adaptif berbasis IRT 1PL: estimasi kemampuan EAP, pemilihan soal dengan informasi Fisher maksimum, pelacakan sesi, dan API Flask/CLI demo.

![Preview latihan-numerasi-adaptif](assets/preview.png)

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

---

> Bagian dari portofolio **100 Proyek Matematika Terapan & Pemodelan Data Indonesia** oleh [@Anggass-piw](https://github.com/Anggass-piw).
