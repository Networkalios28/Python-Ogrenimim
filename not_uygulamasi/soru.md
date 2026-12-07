# Soru: Öğrenci Not Uygulaması

Konsol üzerinden çalışan, dosya tabanlı bir **Öğrenci Not Sistemi** geliştirin.

## İstenen Özellikler

Program kullanıcı çıkış yapana kadar aşağıdaki işlemleri sunmalıdır:

1. **Notları Oku:** Kaydedilmiş tüm öğrencilerin ortalamasına göre harf notlarını ekranda listeler.
2. **Not Gir:** Kullanıcıdan öğrencinin adı, soyadı ve 3 sınav notunu alır; önceki kayıtları silmeden `sinav_notlari.txt` dosyasına ekler.
3. **Notları Kayıt Et:** `sinav_notlari.txt` dosyasındaki tüm öğrencilerin harf notlarını hesaplayıp `sonuclar.txt` dosyasına yazar.
4. **Çıkış:** Programı sonlandırır.

## Harf Notu Tablosu

3 sınav notunun ortalamasına göre harf notu aşağıdaki aralıklara göre belirlenmelidir:

| Ortalama | Harf Notu |
| :--- | :---: |
| 90 - 100 | AA |
| 85 - 89 | BA |
| 80 - 84 | BB |
| 75 - 79 | CB |
| 70 - 74 | CC |
| 65 - 69 | DC |
| 60 - 64 | DD |
| 50 - 59 | FD |
| 50'den küçük | FF |

## Beklenen Çıktı Formatı

Her öğrenci için hesaplanan sonuç aşağıdaki gibi görünmelidir:

```text
Ad Soyad: HARF
```

*(Örnek: `Ali Yılmaz: BA`)*
