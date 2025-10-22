tarif_dasar = {
    "Jakarta": 10000,
    "Bandung": 12000,
    "Surabaya": 15000,
    "Denpasar": 18000
}

def hitung_ongkir(berat_kg, kota, asuransi=False):
    """Menghitung total ongkos kirim berdasarkan kota, berat, dan asuransi."""
    total = tarif_dasar[kota] + 2000 * berat_kg
    if asuransi:
        total += 3000
    return total

kota = input("Masukkan kota tujuan (Jakarta/Bandung/Surabaya/Denpasar): ").title()
berat_kg = float(input("Masukkan berat barang (kg): "))
asuransi_input = input("Apakah ingin asuransi? (ya/tidak): ").lower()

asuransi = True if asuransi_input == "ya" else False

if kota in tarif_dasar:
    total = hitung_ongkir(berat_kg, kota, asuransi)
    print(f"Total ongkir ke {kota}: Rp{total}")
else:
    print("Kota tidak tersedia dalam daftar tarif.")