irtifa = 0
while irtifa < 50:
    print(irtifa)
    irtifa += 10
print(f"İrtifa Sınıra gelidiğinden dolayi döngü sonlandı. {irtifa} ") # en son 40 olacak çünkü 10 10 artıyor ve 50 olmadan duracak.

sayi1 = 5
while sayi1 > 0:
    print(sayi1)
    sayi1 += -1
print("KALKIŞ!")

while True:
    komut = input("Komutu Giriniz:  ")
    if komut == "q" or komut == "Q":
        break
print("Çıktınız. ")

sayi = 10
while True:
    sayi -= 3
    if sayi < 0:
        break
    print(sayi)