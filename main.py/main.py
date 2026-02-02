import json
import os

saldo = 0
total_pemasukan = 0
total_pengeluaran = 0
NAMA_FILE = "saldo.json"

def simpan_saldo():
    with open(NAMA_FILE, "w") as file:
        json.dump({"saldo": saldo, "pemasukan": total_pemasukan, "pengeluaran": total_pengeluaran}, file)
    print("Saldo berhasil disimpan!")

def muat_saldo():
    global saldo, total_pemasukan, total_pengeluaran
    if os.path.exists(NAMA_FILE):
        with open(NAMA_FILE, "r") as file:
            data = json.load(file)
            saldo = data.get("saldo", 0)
            total_pemasukan = data.get("pemasukan", 0)
            total_pengeluaran = data.get("pengeluaran", 0)
    return saldo

def tambah_pemasukan():
    global saldo, total_pemasukan
    jumlah = int(input("Masukkan jumlah pemasukan: "))
    saldo = saldo + jumlah
    total_pemasukan = total_pemasukan + jumlah
    print(f"Pemasukan sebesar Rp {jumlah} berhasil ditambahkan!")
    simpan_saldo()

def tambah_pengeluaran():
    global saldo, total_pengeluaran
    jumlah = int(input("Masukkan jumlah pengeluaran: "))
    if saldo < jumlah:
        print("Peringatan: Saldo tidak cukup!")
    else:
        saldo = saldo - jumlah
        total_pengeluaran = total_pengeluaran + jumlah
        print(f"Pengeluaran sebesar Rp {jumlah} berhasil dikurangi dari saldo!")
        simpan_saldo()

def lihat_saldo():
    print("=" * 35)
    print(f"Saldo saat ini: Rp {saldo}")
    print("=" * 35)

def lihat_laporan():
    print("\n" + "=" * 35)
    print("LAPORAN PEMASUKAN DAN PENGELUARAN")
    print("=" * 35)
    print(f"Total Pemasukan: Rp {total_pemasukan}")
    print(f"Total Pengeluaran: Rp {total_pengeluaran}")
    print("-" * 35)
    print(f"Saldo Akhir: Rp {saldo}")
    print("=" * 35 + "\n")

def menu():
    print("\n=== Aplikasi Pengelola Uang Saku ===")
    print("1. Tambah pemasukan")
    print("2. Tambah pengeluaran")
    print("3. Lihat saldo")
    print("4. Lihat laporan")
    print("5. Keluar")

while True:
    muat_saldo()
    menu()
    pilihan = input("Pilih menu: ")

    if pilihan == "1":
        tambah_pemasukan()
    elif pilihan == "2":
        tambah_pengeluaran()
    elif pilihan == "3":
        lihat_saldo()
    elif pilihan == "4":
        lihat_laporan()
    elif pilihan == "5":
        print("Terima kasih!")
        break
    else:
        print("Pilihan tidak valid")
