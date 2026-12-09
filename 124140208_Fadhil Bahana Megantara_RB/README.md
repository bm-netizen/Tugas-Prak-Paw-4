# Tugas Pertemuan 4 — Dasar Pemrograman Python

**Nama:** Fadhil Bahana Megantara
**NIM:** 124140208
**Kelas:** RB

## Struktur File

```
124140208_Fadhil Bahana Megantara_RB/
├── .gitignore
├── README.md
├── tugas1_bmi.py              # Soal 1
├── tugas2_nilai_mahasiswa.py  # Soal 2
├── math_operations.py         # Soal 3A (modul)
└── main.py                    # Soal 3B (program utama)
```

## Soal 1 — Penghitung BMI (`tugas1_bmi.py`)

Program meminta berat (kg) dan tinggi (m) lewat `input()`, menghitung BMI = berat / (tinggi × tinggi), lalu menentukan kategori dengan `if-elif-else`:

| BMI | Kategori |
|---|---|
| < 18.5 | Berat badan kurang |
| 18.5 – < 25 | Berat badan normal |
| 25 – < 30 | Berat badan berlebih |
| ≥ 30 | Obesitas |

Hasil ditampilkan dengan 2 desimal memakai f-string. Input divalidasi dalam loop: harus angka positif, dan koma diterima sebagai desimal. Jika tinggi dimasukkan dalam cm (> 3), nilainya otomatis dikonversi ke meter.

```bash
python tugas1_bmi.py
```

## Soal 2 — Pengelolaan Nilai Mahasiswa (`tugas2_nilai_mahasiswa.py`)

- Data 6 mahasiswa disimpan sebagai list of dictionary (`nama`, `nim`, `nilai_uts`, `nilai_uas`, `nilai_tugas`).
- Nilai akhir = 30% UTS + 40% UAS + 30% Tugas.
- Grade: A (≥80), B (≥70), C (≥60), D (≥50), E (<50).
- Menampilkan tabel rapi, mahasiswa dengan nilai tertinggi dan terendah (`max`/`min` dengan `lambda`), dan rata-rata kelas.

```bash
python tugas2_nilai_mahasiswa.py
```

## Soal 3 — Modul Matematika (`math_operations.py` + `main.py`)

`math_operations.py` berisi:

- Konstanta: `PI`, `NOL_MUTLAK_CELSIUS`
- Geometri: `luas_persegi`, `keliling_persegi`, `luas_persegi_panjang`, `keliling_persegi_panjang`, `luas_lingkaran`, `keliling_lingkaran`
- Konversi suhu: `celsius_ke_fahrenheit`, `celsius_ke_kelvin`, `fahrenheit_ke_celsius`
- Blok `if __name__ == "__main__"` agar kode demo tidak ikut berjalan saat modul diimpor

`main.py` memanggil semua fungsi tersebut dengan beberapa nilai uji, memakai 3 cara impor:

```python
import math_operations as mo                                   # 1. import modul + alias
from math_operations import PI, luas_persegi, keliling_persegi  # 2. from ... import
from math_operations import celsius_ke_fahrenheit as c_to_f    # 3. from ... import ... as
```

```bash
python main.py
```

## Standar Kode

- Setiap fungsi memiliki docstring (penjelasan, `Args`, `Returns`).
- Mengikuti PEP 8: indentasi 4 spasi, penamaan `snake_case`, dan konstanta `UPPER_CASE`. Sudah dicek dengan `pycodestyle` tanpa error.

## Screenshot Hasil Eksekusi

> Ganti dengan screenshot milikmu.

### Soal 1
![Soal 1](screenshots/soal1.png)

### Soal 2
![Soal 2](screenshots/soal2.png)

### Soal 3
![Soal 3](screenshots/soal3.png)
