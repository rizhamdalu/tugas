data_fluoride = {}

dataDictionary = {
    "loginInfo": True,
    "beratBahan": [int],
    "ayam": []
}
dataMenu = {
    "Sodium Fluoride": {"harga": 10000},
    "Alprazolam": {"harga": 60000},
    "Dihydrogen Monoxide": {"harga": 1000},
    "Fentanyl": {"harga": 500000}
}
dataPesanan = {
    "bahan": ["Sodium Fluoride"] and {"berat": int},
    "bahan": ["Dihydrogen Monoxide"] and {"berat": int},
    "bahan": ["Alprazolam"] and {"berat": int},  
    "bahan": ["Fentanyl"] and {"berat": int}
}
bahanKimia = [
    
]

def log_in():
    if dataDictionary["loginInfo"] == True:
        print("\nAnda Sudah Berada di Suatu Akun!")
    else:
        print("\n=== Menu Log In ===")
        username = input("Username Anda : ")
        password = input("Password anda : ")
        if username in data_fluoride and data_fluoride[username]["password"] == password:
            print("\nAnda telah berhasil Log In ke akun " + username)
            dataDictionary["loginInfo"] = True
        else:
            print("\nUsername atau Password anda salah!")

def sign_up():
    print("\n=== Menu Sign Up ===")
    username = input("Username Anda : ")
    password = input("Password anda : ")
    if username in data_fluoride:
        print("Username tersebut telah digunakan! Mohon gunakan Username lain")
    else:
        data_fluoride[username] = {
        "password": password,
        }
        print("\nAnda telah berhasil membuat akun di fluoride.com")

def beli():
    if dataDictionary["loginInfo"] == True:
        print("\n=== Menu Bahan Kimia ===")
        print("1. Sodium Fluoride")
        print("2. Dihydrogen Monoxide")
        print("3. Alprazolam")
        print("4. Fentanyl")
        opsiBahan = input("\nBahan yang ingin anda beli : ")
        if opsiBahan == "1":
            berat = input("Berat bahan kimia yang ingin dibeli (gram) : ")
            dataPesanan.append(bahanKimia["Sodium Fluoride"])
            print("\nAnda telah berhasil menambahkan " + berat + " gram Sodium Fluoride ke keranjang!")
        elif opsiBahan == "2":
            berat = input("Banyaknya bahan kimia yang ingin dibeli (liter) : ")
            dataPesanan.append({"bahan": "Dihydrogen Monoxide", "berat": berat})    
            print("\nAnda telah berhasil menambahkan " + berat + " liter Dihydrogen Monoxide ke keranjang!")
        elif opsiBahan == "3":
            berat = input("Banyaknya bahan kimia yang ingin dibeli (mg) : ")
            dataPesanan["Alprazolam"] = {"berat": berat}
            print("\nAnda telah berhasil menambahkan " + berat + " miligram Alprazolam ke keranjang!")
        elif opsiBahan == "4":
            berat = input("Banyaknya bahan kimia yang ingin dibeli (mg) : ")
            dataPesanan["Fentanyl"] = {"berat": berat}
            print("\nAnda telah berhasil menambahkan " + berat + " miligram Fentanyl ke keranjang!")
        else:
            print("\nPilihan Tidak Valid!")
    else:
        print("\nPastikan Anda Sudah Memiliki Akun Untuk Lanjut Mengakses fluoride.com")

def keranjang():
    if dataDictionary["loginInfo"] == True:
        if len(dataPesanan) == 0:
            print("\nAnda masih belum memesan apapun!")
        else:
            print("\n=== Keranjang ===")
            for i, s in enumerate(dataPesanan, start=1):
                print(f"{i}. {s["bahan"]} - {s["berat"]}")
    else:
        print("\nPastikan Anda Sudah Memiliki Akun Untuk Lanjut Mengakses fluoride.com")

while True:
    print("\nhttps://fluoride.com")
    print("=== TOKO BAHAM KIMIA ===")
    print("1. Log In")
    print("2. Sign Up")
    print("3. Pembelian Bahan")
    print("4. Cek Kerangjang")
    print("5. Penghapusan Barang di Keranjang")
    print("6. Bayar / Keluar")
    
    pilihan = input("Pilihan Anda : ")

    if pilihan == "1":
        log_in()
    elif pilihan == "2":
        sign_up()
    elif pilihan == "3":
        beli()
    elif pilihan == "4":
        keranjang()
    else:
        print("\nPilihan Tidak Valid!")