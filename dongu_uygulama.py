'''
Soru: 1-100 arasında rastgele üretilecek bir sayıyı aşağı yukarı ifadeleri ile
buldurmaya çalışın. (hak = 5)
    **100 üzerinden puanlama yapın.
    **Hak bilgisini kullanıcıdan alın ve her soru belirtilen can sayısı
      üzerinden hesaplansın.
'''
import random
print("Sayi bilmece oyununa hoş geldiniz. 1-100 arasında bir sayı seçeceğim bakalım bilebilirmisin?")
hak = int(input("Kaç seferde bilebileceğine inanıyorsun? "))
ceza = 100/hak
puan = 100
rnd = random.randint(1,100) 
sayi = int(input("Tahmin giriniz: "))
while rnd != sayi:
    puan = puan - ceza
    if puan < ceza:
        print(f"Puanın kalmadı kaybettin... Seçtiğim sayı: {rnd}")
        break
    if sayi < rnd:
        print(f"Daha yüksek bir tahmin dene bakalım. Kalan puanın: {puan:.2f}")
        sayi = int(input("Şimdi ki tahminin nedir? "))
    else:
        print(f"Seçtiğim sayı daha düşük! Kalan puanın: {puan:.2f}")
        sayi = int(input("Şimdi ki tahminin nedir? "))
if rnd == sayi:
    print(f"Aferin doğru bildin. Puanın: {puan:.2f}")