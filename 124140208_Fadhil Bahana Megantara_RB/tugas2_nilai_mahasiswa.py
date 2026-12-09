"""Soal 2: Program pengelolaan data nilai mahasiswa."""

data_mahasiswa = [
    {"nama": "Andi Pratama", "nim": "122140001",
     "nilai_uts": 78, "nilai_uas": 85, "nilai_tugas": 90},
    {"nama": "Budi Santoso", "nim": "122140002",
     "nilai_uts": 65, "nilai_uas": 70, "nilai_tugas": 75},
    {"nama": "Citra Lestari", "nim": "122140003",
     "nilai_uts": 90, "nilai_uas": 88, "nilai_tugas": 95},
    {"nama": "Dewi Anggraini", "nim": "122140004",
     "nilai_uts": 55, "nilai_uas": 60, "nilai_tugas": 58},
    {"nama": "Eko Saputra", "nim": "122140005",
     "nilai_uts": 40, "nilai_uas": 45, "nilai_tugas": 50},
    {"nama": "Fajar Nugroho", "nim": "122140006",
     "nilai_uts": 72, "nilai_uas": 68, "nilai_tugas": 80},
]


def hitung_nilai_akhir(uts, uas, tugas):
    """Menghitung nilai akhir dengan bobot 30% UTS, 40% UAS, 30% tugas.

    Args:
        uts (float): Nilai UTS.
        uas (float): Nilai UAS.
        tugas (float): Nilai tugas.

    Returns:
        float: Nilai akhir.
    """
    return 0.3 * uts + 0.4 * uas + 0.3 * tugas


def tentukan_grade(nilai):
    """Menentukan grade huruf dari nilai akhir.

    Args:
        nilai (float): Nilai akhir.

    Returns:
        str: Grade A (>=80), B (>=70), C (>=60), D (>=50), atau E (<50).
    """
    if nilai >= 80:
        return "A"
    elif nilai >= 70:
        return "B"
    elif nilai >= 60:
        return "C"
    elif nilai >= 50:
        return "D"
    else:
        return "E"


def proses_data(daftar_mahasiswa):
    """Menambahkan kunci 'nilai_akhir' dan 'grade' ke setiap mahasiswa.

    Args:
        daftar_mahasiswa (list[dict]): Data mahasiswa.

    Returns:
        list[dict]: Salinan data mahasiswa yang sudah dilengkapi
        nilai akhir dan grade.
    """
    hasil = []
    for mhs in daftar_mahasiswa:
        # Dibulatkan 2 desimal agar error floating point (mis. 69.999...)
        # tidak menurunkan grade
        nilai_akhir = round(hitung_nilai_akhir(
            mhs["nilai_uts"], mhs["nilai_uas"], mhs["nilai_tugas"]
        ), 2)
        hasil.append({
            **mhs,
            "nilai_akhir": nilai_akhir,
            "grade": tentukan_grade(nilai_akhir),
        })
    return hasil


def tampilkan_tabel(daftar_mahasiswa):
    """Menampilkan data mahasiswa dalam bentuk tabel.

    Args:
        daftar_mahasiswa (list[dict]): Data yang sudah memiliki
            'nilai_akhir' dan 'grade'.

    Returns:
        None
    """
    garis = "+-----+----------------------+------------+-------------+-------+"
    print(garis)
    print(f"| {'No':<3} | {'Nama':<20} | {'NIM':<10} | "
          f"{'Nilai Akhir':>11} | {'Grade':^5} |")
    print(garis)
    for i, mhs in enumerate(daftar_mahasiswa, start=1):
        print(f"| {i:<3} | {mhs['nama']:<20} | {mhs['nim']:<10} | "
              f"{mhs['nilai_akhir']:>11.2f} | {mhs['grade']:^5} |")
    print(garis)


def cari_tertinggi_terendah(daftar_mahasiswa):
    """Mencari mahasiswa dengan nilai akhir tertinggi dan terendah.

    Args:
        daftar_mahasiswa (list[dict]): Data yang sudah memiliki
            'nilai_akhir'.

    Returns:
        tuple[dict, dict]: (mahasiswa tertinggi, mahasiswa terendah).
    """
    tertinggi = max(daftar_mahasiswa, key=lambda m: m["nilai_akhir"])
    terendah = min(daftar_mahasiswa, key=lambda m: m["nilai_akhir"])
    return tertinggi, terendah


def main():
    """Menjalankan program pengelolaan nilai mahasiswa."""
    print("\n" + "DATA NILAI MAHASISWA".center(67))
    print("Bobot: UTS 30% | UAS 40% | Tugas 30%".center(67))
    hasil = proses_data(data_mahasiswa)
    tampilkan_tabel(hasil)

    tertinggi, terendah = cari_tertinggi_terendah(hasil)
    print(f"Nilai tertinggi: {tertinggi['nama']} ({tertinggi['nim']}) "
          f"- {tertinggi['nilai_akhir']:.2f} [{tertinggi['grade']}]")
    print(f"Nilai terendah : {terendah['nama']} ({terendah['nim']}) "
          f"- {terendah['nilai_akhir']:.2f} [{terendah['grade']}]")

    rata_rata = sum(m["nilai_akhir"] for m in hasil) / len(hasil)
    print(f"Rata-rata kelas: {rata_rata:.2f}")


if __name__ == "__main__":
    main()
