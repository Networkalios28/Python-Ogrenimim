def not_gir():
    name = input("Ad: ")
    surname = input("Soyad: ")
    try:
        not1 = int(input("1. Not: "))
        not2 = int(input("2. Not: "))
        not3 = int(input("3. Not: "))
    except ValueError:
        print("Lütfen sayı giriniz!")
        return

    with open("sinav_notları.txt", "a", encoding="utf-8") as file:
        file.write(f"{name} {surname}:{not1},{not2},{not3}\n")


def hesapla(satir):
    notlar = [int(x) for x in satir[1].split(",")]
    sonuc = sum(notlar) / 3

    if sonuc >= 90:
        harfnotu = "AA"
    elif sonuc >= 85:
        harfnotu = "BA"
    elif sonuc >= 80:
        harfnotu = "BB"
    elif sonuc >= 75:
        harfnotu = "CB"
    elif sonuc >= 70:
        harfnotu = "CC"
    elif sonuc >= 65:
        harfnotu = "DC"
    elif sonuc >= 60:
        harfnotu = "DD"
    elif sonuc >= 50:
        harfnotu = "FD"
    else:
        harfnotu = "FF"

    return f"{satir[0]}, Harf Notu: {harfnotu}, Ortalaması: {sonuc:.2f}\n"


def not_kayıtet():
    ogrenciler = []
    with open("sinav_notları.txt", "r", encoding="utf-8") as file:
        for i in file:
            satir = i.split(":")
            ogrenciler.append(hesapla(satir))

    with open("sonuclar.txt", "w", encoding="utf-8") as file2:
        file2.writelines(ogrenciler)


def not_oku():
    with open("sonuclar.txt", "r", encoding="utf-8") as file:
        for i in file:
            print(i.strip())


while True:
    choice = input("1- Notları Oku\n2- Not Gir\n3- Notları Kayıt Et\n4- Çıkış\n")
    if choice == "1":
        not_oku()
    elif choice == "2":
        not_gir()
    elif choice == "3":
        not_kayıtet()
    elif choice == "4":
        break
    else:
        print("Yanlış tuşlama yaptınız.")
