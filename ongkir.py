def hitung_ongkir(berat_kg, kota, asuransi=False):
    """Menghitung ongkir berdasarkan kota, berat, dan opsi asuransi."""
    
    # Daftar tarif dasar per kota
    tarif_dasar = {
        "jakarta": 10000,
        "bandung": 12000,
        "surabaya": 15000,
        "bali": 18000
    }

    kota = kota.lower()

    if kota not in tarif_dasar:
        return "Kota tidak ditemukan."

    ongkir = tarif_dasar[kota] + (2000 * berat_kg)
    
    if asuransi:
        ongkir += 3000

    return ongkir


print(hitung_ongkir(5, "Jakarta"))
print(hitung_ongkir(3, "Bali", True))
