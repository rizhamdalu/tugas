# A very Yandere Dev inspired code structure

data_fluoride = {}      #Mendeklarasikan dictionary yang kedepannya akan digunakan untuk menyimpan data akun pengguna, seperti username dan password
dataPesanan = []        #Mendeklarasikan list yang kedepannya akan digunakan untuk menyimpan data pesanan bahan kimia

#https://youtu.be/aYr4sJrCN6U
myDictionary = {        #menggunakan dictionary untuk menyimpan informasi login pengguna, entah kenapa bila saya masukan boolean di else if tidak bisa bekerja
    "loginInfo": False, #logiInfo diberi data false agar pengguna perlu melakukan login terlebih dahulu
}

#----------------------------------------------------------------------------------#
#----------------------------------------------------------------------------------#

def login():            #Mendefinisikan fungsi login yang akan digunakan untuk proses login pengguna
    print("\n=== Menu Log In ===")                      #menampilan teks
    if myDictionary["loginInfo"] == True:               #mengecek apabila pengguna sudah login atau tidak, ini agar pengguna tidak dapat login 2 kali 
        print("\nAnda Sudah Berada di Suatu Akun!")     #menampilan teks
    else:                                               #menjalankan program apabila pengguna belum login
        username = input("Username Anda : ")            #meminta input username dari pengguna dan menyimpannya dalam variabel username
        password = input("Password Anda : ")            #meminta input password dari pengguna dan menyimpannya dalam variabel password
        if username in data_fluoride and data_fluoride[username]["password"] == password:       #mengecek apakah username yang dimasukan pengguna ada di dalam data_fluoride dan apakah password yang dimasukan sesuai dengan password tiap username
            print("\nAnda telah berhasil Log In ke akun " + username)                           #menampilan teks
            myDictionary["loginInfo"] = True                                                    #mengubah data loginInfo menjadi True agar pengguna dapat mengakses fitur nomor 3, 4, dan 5
        else:                                                                                   #menjalankan program apabila username atau password salah
            print("\nUsername atau Password anda Salah!")                                       #menampilan teks

#----------------------------------------------------------------------------------#
#----------------------------------------------------------------------------------#

def sign_up():          #Mendefinisikan fungsi signup yang akan digunakan untuk proses signup pengguna
    print("\n=== Menu Sign Up ===")                     #menampilan teks
    username = input("Username Anda : ")                #meminta input username dari pengguna dan menyimpannya dalam variabel username
    password = input("Password Anda : ")                #meminta input password dari pengguna dan menyimpannya dalam variabel password
    if username in data_fluoride:                       #mengecek apakah username sudah ada di di data_fluoride, ini agar nama duplikat tidak dapat terjadi
        print("\nUsername tersebut telah digunakan! Mohon gunakan Username lain")               #menampilan teks
    else:                                               #menjalankan program apabila username belum ada di data_fluoride
        data_fluoride[username] = {                     #menyimpan username dan password di data_fluoride
        "password": password,                           #menyimpan password dengan key "password" agar dapat diakses saat proses login
        }
        print("\nAnda telah berhasil membuat akun di fluoride.com")                         #menampilan teks

#----------------------------------------------------------------------------------#
#----------------------------------------------------------------------------------#

def beli():             #Mendefinisikan fungsi beli yang akan digunakan untuk proses pembelian bahan kimia
    pembelianDuplikat = False                           #variabel boolean apakah pengguna pernah membeli lebih dari satu barang duplikat
    if myDictionary["loginInfo"] == True:               #mengecek apabila pengguna sudah login atau tidak, ini agar pengguna tidak dapat mengakses fitur pembelian bila masih belum login
        print("\n=== Menu Bahan Kimia ===")             #menampilkan teks
        print("1. Sodium Fluoride")                     #menampilkan teks
        print("2. Dihydrogen Monoxide")                 #menampilkan teks
        print("3. Xanax")                               #menampilkan teks
        print("4. Fentanyl")                            #menampilkan teks
        print("5. Kembali ke Menu Utama")               #menampilkan teks
        opsiBahan = input("\nBahan yang ingin anda beli : ")                                #meminta input bahan yang ingin dibeli dari pengguna dan menyimpannya dalam variabel opsiBahan, ini digunakan agar program tahu harus redireksi ke program mana
        
        if opsiBahan == "1":                                                                #menjalankan program apabila pengguna melakukan input nomor 1
            berat = input("Berat bahan kimia yang ingin dibeli (gram) : ")                  #meminta dan menyimpan input user yang kedepannya akan digunakan untuk menyimpan berat bahan
            if berat.isdigit():                                                             #mengecek apakah input berupa angka atau tidak, kode ini ada agar program tidak rusak apabila input bukan angka
                berat = float(berat)                                                        #mengkonversi data menjadi float
                for item in dataPesanan:                                                    #melakukan perulangan untuk objek yang ada di dataPesanan
                    if item["bahan"] == "Sodium Fluoride":                                  #mengecek apakah Sodium ada di dataPesanan
                        item["berat"] += berat                                              #menambahkan data input lama dengan input baru
                        pembelianDuplikat = True                                            #mengubah boolean menjadi true untuk mengkonfirmasi bahwa user telah membeli lebih dari sekali
                    break                                                                   #mengakhiri loop
                if pembelianDuplikat == False:                                              #menjalankan program apabila ini pertama kali user membeli sesuatu                                              
                    dataPesanan.append({"bahan": "Sodium Fluoride", "berat": berat})        #menambahkan data tipe bahan kimia dan berat bahan kimia
                print("\nAnda Telah Berhasil Menambahkan " + str(berat) + " Gram Sodium Fluoride ke Keranjang!")            #menampilkan teks, data float perlu dikonversi ke string agar dapat berfungsi di print
            else:                                                                           #menjalankan program bila user memberi input yang bukan angka
                print("\nInput Bukanlah Angka Yang Valid!")                                 #menampilkan teks

        elif opsiBahan == "2":
            berat = input("Banyak bahan kimia yang ingin dibeli (liter) : ")
            if berat.isdigit():
                berat = float(berat)
                for item in dataPesanan:
                    if item["bahan"] == "Dihydrogen Monoxide":
                        item["berat"] += berat
                        pembelianDuplikat = True
                        break
                if pembelianDuplikat == False:
                    dataPesanan.append({"bahan": "Dihydrogen Monoxide", "berat": berat})
                print("\nAnda Telah Berhasil Menambahkan " + str(berat) + " Liter Dihydrogen Monoxide ke Keranjang!")
            else:
                print("\nInput Bukanlah Angka Yang Valid!")
        
        elif opsiBahan == "3":
            berat = input("Berat bahan kimia yang ingin dibeli (miligram) : ")
            if berat.isdigit():
                berat = float(berat)
                for item in dataPesanan:
                    if item["bahan"] == "Xanax":
                        item["berat"] += berat
                        pembelianDuplikat = True
                        break
                if pembelianDuplikat == False:
                    dataPesanan.append({"bahan": "Xanax", "berat": berat})
                print("\nAnda Telah Berhasil Menambahkan " + str(berat) + " Miligram Xanax ke Keranjang!")
            else:
                print("\nInput Bukanlah Angka Yang Valid!")
        
        elif opsiBahan == "4":
            berat = input("Berat bahan kimia yang ingin dibeli (miligram) : ")
            if berat.isdigit():
                berat = float(berat)
                for item in dataPesanan:
                    if item["bahan"] == "Fentanyl":
                        item["berat"] += berat
                        pembelianDuplikat = True
                        break
                if pembelianDuplikat == False:
                    dataPesanan.append({"bahan": "Fentanyl", "berat": berat})
                print("\nAnda Telah Berhasil Menambahkan " + str(berat) + " Miligram Fentanyl ke Keranjang!")
            else:
                print("\nInput Bukanlah Angka Yang Valid!")
        elif opsiBahan == "5":                                              #menampilkan program apabila user memberi input 5, bila iya, user akan otomatis dikirim kembali ke menu utama
            print("\nKembali ke Menu Utama...")                             #menampilkan teks
        else:                                                               #menampilkan program apabila user memberi input selain angka 1-5
            print("\nInput Bukanlah Opsi Yang Valid!.")                     #menampilkan teks
    else:                                                                   #menjalankan program apabila user masih belum login
        print("\nAnda Harus Memiliki Akun di fluoride.com Sebelum Mengakses Fitur Ini!")                                #menampilkan teks

#----------------------------------------------------------------------------------#
#----------------------------------------------------------------------------------#

def keranjang():                                                            #Mendefinisikan fungsi keranjang yang akan digunakan untuk menampilkan pembelian user
    if myDictionary["loginInfo"] == True:                                   #mengecek apakah user sudah login atau tidak, ini agar user tidak bisa mengakses fitur keranjang bila belum login
        if len(dataPesanan) == 0:                                           #menjalankan program apabila user masih belum memasukan apapun di keranjang
            print("Anda Masih Belum Memesan Apapun!")                       #menampilkan teks
        else:                                                               #menjalankan program apabila user telah memasukan satu barang atau lebih di keranjang
            print("\n=== DATA PESANAN ===")                                 #menampilkan teks
            for i, s in enumerate(dataPesanan, start=1):
                print(f"{i}. {s["bahan"]} - {s["berat"]}")
    else:                                                                   #menjalankan program apabila user masih belum login
        print("\nAnda Harus Memiliki Akun di fluoride.com Sebelum Mengakses Fitur Ini!")                                #menampilkan teks

#----------------------------------------------------------------------------------#
#----------------------------------------------------------------------------------#
        
def hapus():
    if myDictionary["loginInfo"] == True:                                   #mengecek apakah user sudah login atau tidak, ini agar user tidak bisa mengakses fitur hapus barang bila belum login
        print("\n=== Menu Hapus Barang ===")                                #menampilkan teks
        print("1. Sodium Fluoride")                                         #menampilkan teks
        print("2. Dihydrogen Monoxide")                                     #menampilkan teks
        print("3. Xanax")                                                   #menampilkan teks
        print("4. Fentanyl")                                                #menampilkan teks
        print("5. Kembali ke Menu Utama")                                   #menampilkan teks
        opsiHapus = input("\nBahan yang ingin anda hapus : ")               #meminta dan menyimpan input di variabel opsiHapus yang akan digunakan untuk memberi tahu program perlu mengakses if yang mana
        if opsiHapus == "1":                                                #menjalankan program apabila input user berupa angka 1
            beratHapus = input("Berat bahan kimia yang ingin dihapus (gram) : ")                                        #meminta dan menyimpan input user yang kedepannya akan digunakan untuk mengetahui berapa banyak yang perlu dihapus di barang Sodium
            if beratHapus.isdigit():                                        #menjalankan program apabila input user berupa angka
                beratHapus = float(beratHapus)                              #mengkonversi input user menjadi data float, ini berguna agar program dapat melakukan perhitungan
                for item in dataPesanan:                                    #melakukan perulangan untuk objek yang ada di dataPesanan
                    if item["bahan"] == "Sodium Fluoride":                  #mengecek apabila Sodium ada di keranjang
                        item["berat"] -= beratHapus                         #mengurangi total berat sesuai input user
                        if item["berat"] <= 0:                              #menjalankan program apabila barang tersisa 0 gram
                            dataPesanan.remove(item)                        #menghapus jejak barang bila angka telah mencapai 0
            else:                                                           #menjalankan program apabila input user bukanlah sebuah angka
                print("\nInput Bukanlah Angka Yang Valid!")                 #menampilkan teks
        
        elif opsiHapus == "2":
            beratHapus = input("Berat bahan kimia yang ingin dihapus (liter) : ")
            if beratHapus.isdigit():
                beratHapus = float(beratHapus)
                for item in dataPesanan:
                    if item["bahan"] == "Dihydrogen Monoxide":
                        item["berat"] -= beratHapus
                        if item["berat"] <= 0:
                            dataPesanan.remove(item)
            else:
                print("\nInput Bukanlah Angka Yang Valid!")
        
        elif opsiHapus == "3":
            beratHapus = input("Berat bahan kimia yang ingin dihapus (miligram) : ")
            if beratHapus.isdigit():
                beratHapus = float(beratHapus)
                for item in dataPesanan:
                    if item["bahan"] == "Xanax":
                        item["berat"] -= beratHapus
                        if item["berat"] <= 0:
                            dataPesanan.remove(item)
            else:
                print("\nInput Bukanlah Angka Yang Valid!")
        
        elif opsiHapus == "4":
            beratHapus = input("Berat bahan kimia yang ingin dihapus (miligram) : ")
            if beratHapus.isdigit():
                beratHapus = float(beratHapus)
                for item in dataPesanan:
                    if item["bahan"] == "Fentanyl":
                        item["berat"] -= beratHapus
                        if item["berat"] <= 0:
                            dataPesanan.remove(item)
            else:
                print("\nInput Bukanlah Angka Yang Valid!")
        
        elif opsiHapus == "5":                                  #menjalankan program apabila user memberi input angka 5, kode ini bertujuan untuk mengembalikan user kembali ke menu secara instan
            print("\nKembali ke Menu Utama...")                 #menampilkan teks
        else:                                                   #menjalankan program apabila input bukan 1-5
            print("\nInput Bukanlah Opsi Yang Valid!")          #menampilkan teks
    else:                                                       #menjalankan program apabila user masih belum login
        print("\nAnda Harus Memiliki Akun di fluoride.com Sebelum Mengakses Fitur Ini!")            #menampilkan teks
                    
while True:                                                     #terus mengulang ulangi program agar user selalu kembali ke main menu
    print("\nhttps://fluoride.com")                             #menampilkan teks
    print("=== Menu fluoride.com ===")                          #menampilkan teks
    print("1. Log In")                                          #menampilkan teks
    print("2. Sign Up")                                         #menampilkan teks
    print("3. Beli Bahan Kimia")                                #menampilkan teks
    print("4. Cek Keranjang")                                   #menampilkan teks
    print("5. hapus barang di keranjang")                       #menampilkan teks
    print("6. Keluar")                                          #menampilkan teks
    pilihan = input("\nPilih opsi : ")                          #meminta dan menyimpan input user, digunakan agar program tahu perlu menuju kemana sesuai input user
    if pilihan == "1":                                          #menjalankan program apabila user memberi input 1
        login()                                                 #mengaktifkan fungsi login
    elif pilihan == "2":                                        #menjalankan program apabila user memberi input 2
        sign_up()                                               #mengaktifkan fungsi sign_up
    elif pilihan == "3":                                        #menjalankan program apabila user memberi input 3
        beli()                                                  #mengaktifkan fungsi beli
    elif pilihan == "4":                                        #menjalankan program apabila user memberi input 4
        keranjang()                                             #mengaktifkan fungsi keranjang
    elif pilihan == "5":                                        #menjalankan program apabila user memberi input 5
        hapus()                                                 #mengaktifkan fungsi hapus
    elif pilihan == "6":                                        #menjalankan program apabila user memberi input 6
        if len(dataPesanan) == 0:                               #menjalankan program apabila user masih belum memesan apapun
            print("\nAnda Keluar Dari fluoride.com Tanpa Membeli Apapun!")      #menampilkan teks
        else:                                                   #menjalankan program apabila user telah memesan sesuatu
            print("\nAnda Keluar Dari fluoride.com Dengan Membeli :")
            for i, s in enumerate(dataPesanan, start=1):
                print(f"{i}. {s["bahan"]} - {s["berat"]}")    
        break                                                   #mengakhiri program loop
    else:                                                       #menjalankan program apabila input bukan 1-6
        print("\nInput Bukanlah Opsi Yang Valid!.")             #menampilkan teks