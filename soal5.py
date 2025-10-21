import os
import csv
import json
import logging

# --- Konfigurasi logging ---
logging.basicConfig(
    level=logging.INFO,
    format='%(levelname)s: %(message)s'
)

def main():
    try:
        logging.info("Program dimulai...")

        # 1) Membuat folder data
        os.makedirs("data", exist_ok=True)

        # 2) Menulis CSV data/presensi.csv
        with open("data/presensi.csv", "w", newline="") as f:   
            writer = csv.writer(f)
            writer.writerow(["nim", "nama", "hadir_uts"])
            writer.writerow(["230103140", "Lintang", 1])
            writer.writerow(["230103132", "Egie", 0])
            writer.writerow(["230103256", "Ivan", 1])
            writer.writerow(["230103124", "Bagus", 1])

        logging.info("File CSV berhasil dibuat.")

        # 3) Membaca kembali CSV dan menghitung data
        with open("data/presensi.csv", "r") as f:
            reader = csv.DictReader(f)
            data = list(reader)
            total = len(data)
            hadir = sum(int(row["hadir_uts"]) for row in data)
            persentase = (hadir / total) * 100

        # Simpan ke JSON
        ringkasan = {
            "total_mahasiswa": total,
            "hadir": hadir,
            "persentase": round(persentase, 2)
        }

        with open("data/ringkasan.json", "w") as f:
            json.dump(ringkasan, f, indent=4)

        logging.info("Ringkasan berhasil disimpan ke data/ringkasan.json")

    except Exception as e:
        logging.error(f"Terjadi kesalahan: {e}")

if __name__ == "__main__":
    main()
