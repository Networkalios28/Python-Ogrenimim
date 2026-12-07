# ==========================================
# BÖLÜM 1: ATAMA OPERATÖRLERİ
# ==========================================

x, y, z = 2, 5, 10
numbers = 1, 5, 7, 10, 6

# 1- Kullanıcıdan aldığınız 2 sayının çarpımı ile x, y, z toplamının farkı nedir?
sayi1 = int(input("1. sayıyı giriniz: "))
sayi2 = int(input("2. sayıyı giriniz: "))
carpim = sayi1 * sayi2
fark = carpim - (x + y + z)
print("Fark:", fark)

# 2- y'nin x'e kalansız bölümünü hesaplayınız.
bolum = y // x
print("Bölüm:", bolum)

# 3- (x, y, z) toplamının mod 3'ü nedir?
mod = (x + y + z) % 3
print("Mod:", mod)

# 4- y'nin x. kuvvetini hesaplayınız.
kuvvet = y ** x
print("Kuvvet:", kuvvet)

# 5- x, *y, z = numbers işlemine göre z'nin küpü kaçtır?
x, *y, z = numbers
kup = z ** 3
print("Z'nin küpü:", kup)

# 6- x, *y, z = numbers işlemine göre y'nin değerleri toplamı kaçtır?
toplam = sum(y)
print("Y'nin değerleri toplamı:", toplam)


# ==========================================
# BÖLÜM 2: KARŞILAŞTIRMA VE MANTIKSAL OPERATÖRLER
# ==========================================

# 1- Girilen 2 sayıdan hangisi büyüktür?
a = int(input("1. sayıyı giriniz: "))
b = int(input("2. sayıyı giriniz: "))
if a > b:
    print("1. sayı büyüktür.")
elif a == b:
    print("İki sayı eşittir.")
else:
    print("2. sayı büyüktür.")

# 2- Kullanıcıdan vize (%30) ve final (%70) notunu alıp ortalama hesaplayınız.
#    Eğer ortalama 50 ve üstündeyse geçti, değilse kaldı yazdırın.
vize = float(input("Vize notunu giriniz: "))
final = float(input("Final notunu giriniz: "))
ortalama = (vize * 0.30) + (final * 0.70)
if ortalama < 50:
    print(f"Dersi geçemediniz, notunuz: {ortalama:.2f}")
else:
    print(f"Dersi geçtiniz, notunuz: {ortalama:.2f}")

# 3- Girilen bir sayının tek mi çift mi olduğunu yazdırın.
sayi3 = int(input("Sayı giriniz: "))
if sayi3 % 2 == 0:
    print("Sayı çifttir.")
else:
    print("Sayı tektir.")

# 4- Girilen bir sayının negatif, pozitif veya nötr durumunu yazdırın.
sayi4 = int(input("Sayı giriniz: "))
if sayi4 < 0:
    print("Sayı negatiftir.")
elif sayi4 == 0:
    print("Sayı nötrdür.")
else:
    print("Sayı pozitiftir.")

# 5- Parola ve email bilgisini isteyip doğruluğunu kontrol ediniz.
#    (email: email@sadikturan.com, parola: abc123)
email = "email@sadikturan.com"
parola = "abc123"
mail = input("Maili giriniz: ").strip()
password = input("Şifreyi giriniz: ").strip()
if mail == email and password == parola:
    print("Giriş başarılı.")
elif mail == email or password == parola:
    print("Mail veya şifre yanlış.")
else:
    print("Girdiğiniz bilgiler yanlış.")

# 6- Kişinin ad, kilo ve boy bilgilerini alıp kilo indekslerini hesaplayınız.
#    Formül: (Kilo / boy uzunluğunun karesi)
#    0-18.4    => Zayıf
#    18.5-24.9 => Normal
#    25.0-29.9 => Fazla Kilolu
#    30.0-34.9 => Şişman (Obez)
ad = input("Adınız: ").strip()
kilo = float(input("Kilonuz (kg): "))
boy = float(input("Boyunuz (metre, örn: 1.75): "))
indeks = kilo / (boy ** 2)

if 0 <= indeks < 18.5:
    durum = "Zayıf"
elif 18.5 <= indeks < 25.0:
    durum = "Normal"
elif 25.0 <= indeks < 30.0:
    durum = "Fazla Kilolu"
elif 30.0 <= indeks <= 34.9:
    durum = "Şişman (Obez)"
else:
    durum = "Aralık dışı (34.9 üzeri veya geçersiz değer)"

print(f"{ad}, kilo indeksiniz: {indeks:.2f} -> {durum}")
