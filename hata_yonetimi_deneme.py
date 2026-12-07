import re

# 1: Liste içindeki sayısal değerleri bulunuz.
liste = ["1", "2", "5a", "10b", "abc", "10", "50"]

for i in liste:
    try:
        sayi = int(i)
        print(sayi)
    except ValueError:
        continue

# 2: Kullanıcı 'q' değerini girmedikçe aldığımız değerin sayı olduğundan emin oluyoruz.
while True:
    try:
        sayi = input("Sayı giriniz (çıkmak için q giriniz): ").strip()
        if sayi == "q":
            break
        sayimi = int(sayi)
        print(f"Evet, bu bir sayı: {sayimi}")
    except ValueError:
        print("Sadece sayı giriniz!")

# 3: Girilen parola içinde Türkçe karakter hatası veriyoruz.
def control(password):
    if re.search("[öıçğşüÖİÇĞŞÜ]", password):
        raise Exception("Lütfen Türkçe karakter kullanmayınız!")
    else:
        print("Şifreniz güvenli.")


password = input("Lütfen şifrenizi giriniz: ")
try:
    control(password)
except Exception as s:
    print(s)

# 4: Faktöriyel fonksiyonu oluşturup fonksiyona gelen değer için hata mesajları veriyoruz.
def factorial(number):
    number = int(number)
    if number <= 1:
        return 1
    return number * factorial(number - 1)


try:
    sayi = input("Faktöriyelini istediğiniz sayıyı giriniz: ").strip()
    if not sayi.isdigit():
        raise Exception("Lütfen sadece pozitif bir tam sayı giriniz!")
    fac = factorial(sayi)
    print(f"{sayi}! = {fac}")
except Exception as s:
    print(s)
