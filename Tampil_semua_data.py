from database import inventory_gudang  # Mengambil data dari file database.py

# Sistem Menu
while True:
    print("=== SISTEM GUDANG ===")
    print("1. Cek stok barang")
    print("2. Masukan barang")
    print("3. Keluarkan barang")
    print("4. Keluar program")

    pilihan = str(input("Pilih menu: "))

    if pilihan == "1":
        print(" ")
        print("=== SISTEM CEK STOK BARANG ===")
        print("1. Tampilkan semua data")
        print("2. Filter data")
        pilihan_stok = str(input("Pilih menu: "))

        # tampilan ful data
        if pilihan_stok == "1":

            #Membuat bagian header
            print(f"{'No':<3} | {'Produk':<15} | {'Tanggal':<12} | {'Merek':<14}")
            print("-"*55)

            # Looping untuk menampilkan barang
            for i, barang in enumerate(inventory_gudang, 1):

                # Kaitkan ke variabel
                nama = barang["produk"]
                tanggal = barang["tanggal_masuk"]
                merek = barang["merek"]

                #Menampilakan data 
                print(f"{i:<3} | {nama:<15} | {tanggal:<12} | {merek:<14}|")

            # Tombol kembali
            input("\nTekan Enter untuk kembali ke menu utama...") 
            # agar otomatis balik ke menu paling atas.

    