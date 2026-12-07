# Trafiğe çıkış tarihi alınan bir aracın servis zamanını aşağıdaki bilgilere
# göre hesaplayınız.
# 1. Bakım => 1. yıl
# 2. Bakım => 2. yıl
# 3. Bakım => 3. yıl
# ** Süre hesabını alınan gün, ay, yıl bilgisine göre gün bazlı hesaplayınız
# datetime modülünü kullanmanız gerekiyor.
# (simdi) - (2018/8/1) => gün
import datetime

tarih =input("aracın trafiğe çıkış tarihini giriniz(yıl/ay/gün):").split("/")

eskitarih = datetime.datetime(int(tarih[0]),int(tarih[1]),int(tarih[2]))
butarih = datetime.datetime.now()
days = (butarih - eskitarih).days
if days <= 365:
    print("1. Bakım.")
elif days >365 and days<=(365*2):
    print("2. Bakım.")
elif days >(365*2) and days<=(365*3):
    print("3. Bakım.")
else:
    print("Araç 3 yıldan eski bakım tarihi dolmuş.")