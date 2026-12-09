"""Modul math_operations: fungsi geometri dan konversi suhu."""

PI = 3.141592653589793
NOL_MUTLAK_CELSIUS = -273.15


# ---------- Geometri ----------

def luas_persegi(sisi):
    """Menghitung luas persegi.

    Args:
        sisi (float): Panjang sisi.

    Returns:
        float: Luas = sisi * sisi.
    """
    return sisi * sisi


def keliling_persegi(sisi):
    """Menghitung keliling persegi.

    Args:
        sisi (float): Panjang sisi.

    Returns:
        float: Keliling = 4 * sisi.
    """
    return 4 * sisi


def luas_persegi_panjang(panjang, lebar):
    """Menghitung luas persegi panjang.

    Args:
        panjang (float): Panjang.
        lebar (float): Lebar.

    Returns:
        float: Luas = panjang * lebar.
    """
    return panjang * lebar


def keliling_persegi_panjang(panjang, lebar):
    """Menghitung keliling persegi panjang.

    Args:
        panjang (float): Panjang.
        lebar (float): Lebar.

    Returns:
        float: Keliling = 2 * (panjang + lebar).
    """
    return 2 * (panjang + lebar)


def luas_lingkaran(jari_jari):
    """Menghitung luas lingkaran.

    Args:
        jari_jari (float): Jari-jari lingkaran.

    Returns:
        float: Luas = PI * r * r.
    """
    return PI * jari_jari * jari_jari


def keliling_lingkaran(jari_jari):
    """Menghitung keliling lingkaran.

    Args:
        jari_jari (float): Jari-jari lingkaran.

    Returns:
        float: Keliling = 2 * PI * r.
    """
    return 2 * PI * jari_jari


# ---------- Konversi suhu ----------

def celsius_ke_fahrenheit(celsius):
    """Mengonversi suhu dari Celsius ke Fahrenheit.

    Args:
        celsius (float): Suhu dalam Celsius.

    Returns:
        float: Suhu dalam Fahrenheit = (C * 9/5) + 32.
    """
    return celsius * 9 / 5 + 32


def celsius_ke_kelvin(celsius):
    """Mengonversi suhu dari Celsius ke Kelvin.

    Args:
        celsius (float): Suhu dalam Celsius.

    Returns:
        float: Suhu dalam Kelvin = C + 273.15.
    """
    return celsius - NOL_MUTLAK_CELSIUS


def fahrenheit_ke_celsius(fahrenheit):
    """Mengonversi suhu dari Fahrenheit ke Celsius.

    Args:
        fahrenheit (float): Suhu dalam Fahrenheit.

    Returns:
        float: Suhu dalam Celsius = (F - 32) * 5/9.
    """
    return (fahrenheit - 32) * 5 / 9


if __name__ == "__main__":
    # Hanya berjalan jika file ini dieksekusi langsung, tidak saat diimpor
    print("Modul math_operations. Jalankan main.py untuk demo.")
