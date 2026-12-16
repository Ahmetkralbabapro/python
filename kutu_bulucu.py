#GEREKSİNİMLER
#[] Kodlar ve konumlar bir sözlükte tutulacak
#[] Kod girilince konum yazdırılacak
#[] Olmayan kod Konuşulunca bulunamadı diyecek
#[] En az iki fonksiyonla yazılmış olacak
#[] En az 3 commit olacak
#"P-102": "A-3"
#"P-103": "A-4"
#"P-104": "A-5"
#"P-105": "A-6"
#"P-106": "A-7"


# FONKSİYON ADLARI
# 1- Alanlar
# ne alır: Lokasyon
# ne döndürür (String)
# içine input veya print koymayı genelde tercih etmem dışına koyarım

# 2- Sorma
# ne alır (Lokasyon kodları)
# ne döndürür(İnt)
# fonksiyonun içine input veya print tercih etmem.

# Program kullanıcıdan bilgileri alıp kontrolü sağlatıp önümüze sunduğunda biter.

# 1- Kullanıcıdan lokasyon istenir.
# 2- kullanıcıdan görülüp görülmediği ve kaç kez görüldüğü sorulur
# 3- sözlük içerisine kodlanır ve kullanıcıya sunulur

# 1- Kullanıcı harf büyük küçüklüğüne dikkat etmez ise / önceden düşünülüp önlenir.
# 2- kullanıcı hiç alan girmezse / uyarılır
# 3- kullanıcı olmayan bir alanı girerse / bulunamadı mesajı verilir.
# 4- çıkmak için q/Q yazılır ve küçük büyük uyumsuzluğu kodlarken önlenir

# Test 1: "P-102" → "A-3"
# Test 2: "P-103" → "A-4"
# Test 3: "P-104" → "A-5"
# Test 4: "P-105" → "BULUNAMADI"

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
    x = input("Bulmak İstediğin Kod Nedir? Çıkmak İçin q/Q. ")
    if x == "Q" or x == "q":
        print("Görüşmek Üzere ")
        break
    else:
        y = konum_bul(kutular,x)
        z = mesaj_hazirla(x,y)
        print(z)