# Bir bankamatik uygulaması yapalım.

hesaplar = [
    {
       "ad":"Zeynep Demir",
        "hesapno":"TR00000000000",
        "bakiye":2000,
        "ekhesap":2000 
    },
    {
       "ad":"Ali Güney",
        "hesapno":"TR00000000001",
        "bakiye":3000,
        "ekhesap":2000
    }
]
def paraCek(hesap,bakiye):
    if hesap["bakiye"] >= bakiye:
        hesap["bakiye"] -= bakiye
        print(f"İşleminiz başarıyla tamamlandı yeni bakiye:{hesap["bakiye"]}")
    else:
        if (hesap["bakiye"] + hesap["ekhesap"]) >= bakiye:
            sorgu = input("Bakiye yetersiz ek hesap bakiyesini kullanmak ister misiniz(e/h)?").strip().lower()
            if sorgu == "e":
                hesap["ekhesap"] = (hesap["bakiye"] + hesap["ekhesap"]) - bakiye
                hesap["bakiye"] = 0
                print(f"İşlem gerçekleştirildi yeni ek hesap bakiyeniz: {hesap["ekhesap"]}")
            else:
                print("işlem iptal edildi.")
        else:
            print("Bu işlem için bakiyeniz yeterli değildir.")
            
def paraYatir(hesap,bakiye):
    secim = input("Hangi hesaba para yatırmak istiyorsunuz(Kendi Hesabım/Ek Hesabım)?").strip().lower()
    if secim == "kendi hesabım":
        hesap["bakiye"] += bakiye
        print(f"İşlem gerçekleştirildi yeni hesap bakiyeniz:{hesap["bakiye"]}")
    elif secim == "ek hesabım":
        hesap["ekhesap"] += bakiye
        print(f"İşlem gerçekleştirildi yeni ek hesap bakiyeniz:{hesap["ekhesap"]}")
    else:
        print("yanlış atama yaptınız işlem iptal ediliyor.")

def hesapSorgula(hesap):
    print(f"İsim:{hesap["ad"]}\nHesap No:{hesap["hesapno"]}\nBakiye:{hesap["bakiye"]}\nEk Hesap Bakiyesi:{hesap["ekhesap"]}")

while True:
    no = input("Hesap numaranızı giriniz:").strip()
    if no == "çıkış":
        print("Tekrar görüşmek üzere.")
        break
    bulundu = False
    for i in hesaplar:
        if i["hesapno"] == no:
            bulundu = True
            print("Lütfen gerçekleştireceğiniz işlemi yazınız:")
            islem = input("(Para Çek) (Para Yatır) (Hesap Sorgula)").strip().lower()
            if islem == "para çek":
                bakiye = int(input("Çekmek istediğiniz tutarı giriniz:"))
                paraCek(i,bakiye)
            elif islem == "para yatır":
                bakiye = int(input("Yatırmak istediğiniz tutarı giriniz:"))
                paraYatir(i,bakiye)
            elif islem == "hesap sorgula":
                hesapSorgula(i)
            else:
                print("Yanlış işlem girdiniz")
    if not bulundu:
        print("Böyle bir hesap numarası bulunamadı!")