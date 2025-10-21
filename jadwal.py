def jadwal_hari(hari=None):
    jadwal = {
        "senin": "Algoritma dan Pemrograman",
        "selasa": "Struktur Data",
        "rabu": "Basis Data",
        "kamis": "Pemrograman Web",
        "jumat": "Kecerdasan Buatan"
    }

    if hari:
        hari = hari.lower()
        if hari in jadwal:
            print(f"Jadwal hari {hari.capitalize()} adalah {jadwal[hari]}")
        else:
            print("Tidak ada jadwal pada hari tersebut")
    else:
        print("📅 Daftar semua jadwal:")
        for h, matkul in jadwal.items():
            print(f"- {h.capitalize()}: {matkul}")

jadwal_hari("Selasa") 
