import random
tahminhakki = 5#oyundaki tahmin hakkını tanımlıyoruz
sayi = random.randint(1,100)#rastgele bir sayı seçtiriyoruz bilgisayara
while True:   # döngüye sokuyoruz
    tahmin1 = (input("SAYI TAHMİN EDİNİZ:  1 İLE 100 ARASINDA. "))#sayı istiyoruz
    try:
        tahmin = int(tahmin1)
    except ValueError:
        print("Lütfen Geçerli Bir Sayı Giriniz. ")
        continue
    if tahmin == sayi:# alttaki satırlarda deniyoruz ve küçük büyük olduğunu söylüyoruz.
        print("BRAVO BİLDİNİZ. ")
        break
    elif tahmin > sayi and 100 >= tahmin > 0:
        print("DAHA KÜÇÜK Bİ SAYI DENEYİNİZ. ")
    elif tahmin < sayi and 100 >= tahmin > 0:
        print("DAHA BÜYÜK Bİ SAYI DENEYİNİZ. ")
    else:
        print("GEÇERSİZ GİRİŞ SAPTANDI. BİR DAHA GİRİNİZ: ")
        continue
    tahminhakki -= 1
    if tahminhakki == 0: # ve son olarak tahmin hakkını eksiltip bittiyse döngüden çıkartıyoruz.
        print(f"HAKKINIZ BİTTİ MAÇ BİTTİ.  SAYI:{sayi} ")
        break
    print(f"KALAN HAK: {tahminhakki}")
        
    
