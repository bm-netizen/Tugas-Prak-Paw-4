"""Soal 3: Program utama yang menggunakan modul math_operations.

Menggunakan tiga cara impor:
1. import modul (dengan alias)
2. from modul import nama_fungsi
3. from modul import nama_fungsi as alias
"""

import math_operations as mo
from math_operations import PI, luas_persegi, keliling_persegi
from math_operations import celsius_ke_fahrenheit as c_to_f


def judul(teks):
    """Mencetak judul bagian.

    Args:
        teks (str): Teks judul.

    Returns:
        None
    """
    print("\n" + "=" * 50)
    print(teks.center(50))
    print("=" * 50)


def demo_geometri():
    """Mendemonstrasikan fungsi luas dan keliling bangun datar."""
    judul("PERHITUNGAN BANGUN DATAR")
    print(f"Konstanta PI = {PI:.5f}\n")

    print("Persegi")
    for sisi in [4, 7.5, 10]:
        print(f"  sisi = {sisi:<5} -> luas = {luas_persegi(sisi):>8.2f}, "
              f"keliling = {keliling_persegi(sisi):>7.2f}")

    print("\nPersegi Panjang")
    for panjang, lebar in [(5, 3), (8, 4.5), (12, 6)]:
        luas = mo.luas_persegi_panjang(panjang, lebar)
        keliling = mo.keliling_persegi_panjang(panjang, lebar)
        print(f"  p = {panjang:<3} l = {lebar:<4} -> luas = {luas:>8.2f}, "
              f"keliling = {keliling:>7.2f}")

    print("\nLingkaran")
    for r in [7, 10, 14]:
        print(f"  r = {r:<5}    -> luas = {mo.luas_lingkaran(r):>8.2f}, "
              f"keliling = {mo.keliling_lingkaran(r):>7.2f}")


def demo_suhu():
    """Mendemonstrasikan fungsi konversi suhu."""
    judul("KONVERSI SUHU")
    print(f"{'Celsius':>10} | {'Fahrenheit':>10} | {'Kelvin':>10}")
    print("-" * 36)
    for c in [-40, 0, 25, 37, 100]:
        print(f"{c:>10.2f} | {c_to_f(c):>10.2f} | "
              f"{mo.celsius_ke_kelvin(c):>10.2f}")

    print("\nFahrenheit ke Celsius")
    for f in [32, 98.6, 212]:
        print(f"  {f:>6} F = {mo.fahrenheit_ke_celsius(f):>6.2f} C")


def main():
    """Menjalankan seluruh demo modul math_operations."""
    demo_geometri()
    demo_suhu()
    print()


if __name__ == "__main__":
    main()
