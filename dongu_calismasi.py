# Kullanıcıdan alacağınız sınırsız ürün bilgisini urunler listesi içinde saklayınız.
#   ** Ürün sayısını kullanıcıya sorun.
#   ** Dictionary listesi yapısı (name, price) şeklinde olsun.
#   ** Ürün ekleme işlemi bittiğinde ürünleri ekranda While kullanarak listeleyin.

sayi = int(input("Kaç ürün gireceksiniz? "))
urunler = []
for i in range(sayi):
    name = input("Ürün ismini giriniz: ")
    price = input("Ürün fiyatını giriniz: ")
    urunler.append({
        "name" : name,
        "price": price
    })
sayi = 0
while sayi < len(urunler):
    print(f"Ürün: {urunler[sayi]['name']} Fiyatı: {urunler[sayi]['price']}")
    sayi += 1