kutular =  {"P-101":"A-3",
            "P-102":"A-4",
            "P-103":"A-5",
            "P-104":"A-6",
              }

def konum_bul(sozluk,kod):
    if kod in sozluk:
        return sozluk[kod]
    else:
        return "BULUNAMADI"

print(konum_bul(kutular, "P-102") == "A-4")
print(konum_bul(kutular, "P-101") == "A-3")
print(konum_bul(kutular, "P-103") == "A-5")
print(konum_bul(kutular, "P-104") == "A-6")
print(konum_bul(kutular, "P-999") == "BULUNAMADI")

def mesaj_hazirla(kod,konum):
     if konum == "BULUNAMADI":
         return (f"{kod} Bulunamadı.")
     else:
         return (f"{kod} kutusu {konum} konumunda. ")

while True:
    kod = input("Bulmak İstediğin Kod Nedir? Çıkmak İçin q/Q. ")
    if kod.strip() == "":
        print("Lütfen Kod giriniz. ")
        continue
    elif kod == "Q" or kod == "q":
        print("Görüşmek Üzere ")
        break
    else:
        konum = konum_bul(kutular,kod)
        sonuc = mesaj_hazirla(kod,konum)
        print(sonuc)