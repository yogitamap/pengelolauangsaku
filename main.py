import json

saldo = 0

def simpan_saldo():
    """Menyimpan saldo ke file JSON"""
    with open('saldo.json', 'w') as file:
        json.dump({'saldo': saldo}, file)

def muat_saldo():
    """Memuat saldo dari file JSON"""
    global saldo
    try:
        with open('saldo.json', 'r') as file:
            data = json.load(file)
            saldo = data['saldo']
    except FileNotFoundError:
        saldo = 0

def tambah_pemasukan():
    global saldo
    jumlah = int(input("Masukkan jumlah pemasukan: "))
    saldo += jumlah
    simpan_saldo()
    print(f"Pemasukan berhasil ditambahkan! Saldo sekarang: Rp{saldo}")

def tambah_pengeluaran():
    global saldo
    jumlah = int(input("Masukkan jumlah pengeluaran: "))
    if jumlah > saldo:
        print("Saldo tidak cukup!")
    else:
        saldo -= jumlah
        simpan_saldo()
        print(f"Pengeluaran berhasil dicatat! Saldo sekarang: Rp{saldo}")

def lihat_saldo():
    print("="*35)
    print(f"Saldo Anda: Rp{saldo}")
    print("="*35)

def menu():
    print("\n=== Aplikasi Pengelola Uang Saku ===")
    print("1. Tambah pemasukan")
    print("2. Tambah pengeluaran")
    print("3. Lihat saldo")
    print("4. Keluar")

muat_saldo()

while True:
    menu()
    pilihan = input("Pilih menu: ")

    if pilihan == "1":
        tambah_pemasukan()
    elif pilihan == "2":
        tambah_pengeluaran()
    elif pilihan == "3":
        lihat_saldo()
    elif pilihan == "4":
        print("Terima kasih!")
        break
    else:
        print("Pilihan tidak valid")