import random
kelimeler_list = [
    "masa", "sandalye", "bilgisayar", "telefon", "kitap",
    "kalem", "defter", "okul", "çanta", "araba",
    "bisiklet", "ev", "kapı", "pencere", "aydınlatma",
    "lamba", "buzdolabı", "mutfak", "televizyon", "sofa",
    "yastık", "halı", "perde", "resim", "saat",
    "ayakkabı", "elbise", "şapka", "gözlük", "telefon",
    "kamera", "müzik", "çikolata", "meyve", "sebze",
    "çiçek", "ağaç", "deniz", "güneş", "bulut"
]
adam_resimleri = [
"""
  +---+
  |   |
      |
      |
      |
      |
=========""",
"""
  +---+
  |   |
  O   |
      |
      |
      |
=========""",
"""
  +---+
  |   |
  O   |
  |   |
      |
      |
=========""",
"""
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========""",
"""
  +---+
  |   |
  O   |
 /|\\  |
      |
      |
=========""",
"""
  +---+
  |   |
  O   |
 /|\\  |
 /    |
      |
=========""",
"""
  +---+
  |   |
  O   |
 /|\\  |
 / \\  |
      |
========="""
]

kelime=random.choice(kelimeler_list)
deneme_hakki=10
yanlis_sayisi=0
gosterim= ["_"]*len(kelime)

print("Adam asmaca oyununa hoşgeldiniz!")
print(" ".join(gosterim))

def tahmin(kelime,gosterim,deneme_hakki,yanlis_sayisi):
    kullanici_tahmini=input("Bir harf tahmin edin:").lower()
    if kullanici_tahmini==kelime:
        print("tebrikler kazandınız")
        gosterim=list(kelime)

    elif kullanici_tahmini in kelime:
        for i in range(len(kelime)):
            if kelime[i]==kullanici_tahmini:
                gosterim[i]=kullanici_tahmini
        print(f"{deneme_hakki} tahmin hakkınız kaldı")

    else:
        deneme_hakki-=1
        yanlis_sayisi+=1
        print(f"{kullanici_tahmini} harfi bulunmamaktadır")
        print(f"{deneme_hakki} tahmin hakkınız kaldı")

        if yanlis_sayisi>0 and yanlis_sayisi<= len(adam_resimleri):
            print(adam_resimleri[yanlis_sayisi-1])
    print(" ".join(gosterim))

    return gosterim, deneme_hakki, yanlis_sayisi

while deneme_hakki >0 and "_" in gosterim and yanlis_sayisi < 7:
    gosterim,deneme_hakki,yanlis_sayisi=tahmin(kelime,gosterim,deneme_hakki,yanlis_sayisi)

if  yanlis_sayisi==7:
    gosterim = list(kelime)  # tüm kelimeyi aç
    print(" ".join(gosterim))
    print(f"Kaybettiniz :( Kelime: {kelime}")




