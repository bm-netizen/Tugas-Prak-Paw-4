"""Soal 1: Program penghitung BMI (Body Mass Index)."""


def hitung_bmi(berat, tinggi):
    """Menghitung nilai BMI.

    Args:
        berat (float): Berat badan dalam kilogram.
        tinggi (float): Tinggi badan dalam meter.

    Returns:
        float: Nilai BMI = berat / (tinggi * tinggi).
    """
    return berat / (tinggi * tinggi)


def kategori_bmi(bmi):
    """Menentukan kategori BMI.

    Args:
        bmi (float): Nilai BMI.

    Returns:
        str: Kategori BMI (Berat badan kurang, Berat badan normal,
        Berat badan berlebih, atau Obesitas).
    """
    if bmi < 18.5:
        return "Berat badan kurang"
    elif bmi < 25:
        return "Berat badan normal"
    elif bmi < 30:
        return "Berat badan berlebih"
    else:
        return "Obesitas"


def input_angka_positif(pesan):
    """Meminta input angka positif dari pengguna sampai valid.

    Args:
        pesan (str): Teks yang ditampilkan saat meminta input.

    Returns:
        float: Angka positif yang dimasukkan pengguna.
    """
    while True:
        try:
            nilai = float(input(pesan).replace(",", "."))
            if nilai > 0:
                return nilai
            print("  Nilai harus lebih dari 0.")
        except ValueError:
            print("  Masukkan angka yang valid.")


def main():
    """Menjalankan program BMI secara interaktif."""
    print("=" * 40)
    print("       PROGRAM PENGHITUNG BMI")
    print("=" * 40)

    berat = input_angka_positif("Masukkan berat badan (kg): ")
    tinggi = input_angka_positif("Masukkan tinggi badan (m) : ")

    # Toleransi jika pengguna memasukkan tinggi dalam cm
    if tinggi > 3:
        tinggi = tinggi / 100
        print(f"  (Tinggi dikonversi ke meter: {tinggi:.2f} m)")

    bmi = hitung_bmi(berat, tinggi)
    kategori = kategori_bmi(bmi)

    print("-" * 40)
    print(f"Berat badan : {berat:.1f} kg")
    print(f"Tinggi badan: {tinggi:.2f} m")
    print(f"Nilai BMI   : {bmi:.2f}")
    print(f"Kategori    : {kategori}")
    print("=" * 40)


if __name__ == "__main__":
    main()
