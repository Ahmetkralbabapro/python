batarya1 = int(input("Bataryanız Kaç: Tam sayı olarak giriniz."))
ruzgar = input("Rüzgar Sert Mi? ")

hazir = 100 >= batarya1 >= 50 and (ruzgar == "hayır" or ruzgar == "Hayır" or ruzgar == "Hayir" or ruzgar == "hayir")
if hazir:
    print("KALKIŞ")
elif batarya1 > 100:
    print("Yüksek olamaz ")
elif batarya1 < 0:
    print("SALLAMA")
else:
    print("kalkış yok")