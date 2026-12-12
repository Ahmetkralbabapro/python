gorulenler = []
while True:
    sayi = input("İşaret Numarası Giriniz, Çıkmak İçin q ya basınız. ")
    if sayi == "q":
        break
    try:
        sayi = int(sayi)
        gorulenler.append(sayi)
    except ValueError:
        print("Geçersiz Giriş. Lütfen bir sayı veya 'q' girin.")    
print(gorulenler)
print(len(gorulenler))

def kac_kez_goruldu(liste,numara):
    sayac = 0
    for eleman in liste:
        if eleman == numara:
            sayac += 1
    return sayac

ahmetsayi = int(input("İstediğiniz Sayı Nedir? "))
print("Sayınız bu kadar görüldü: ",kac_kez_goruldu(gorulenler,ahmetsayi))
print(kac_kez_goruldu([12, 7, 12], 12) == 2)
print(kac_kez_goruldu([11, 7, 12], 12) == 1)
print(kac_kez_goruldu([13, 7, 12], 12) == 1)
print(kac_kez_goruldu([], 12) == 0)