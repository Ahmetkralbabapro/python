print("5" + "3") # bence 53 yazar
print(5 + 3)  # bence 8 yazar
print(int("5") + 3)  #bence beşi int olarak alır ve 8 yazar

cevap = input("Devam? (e/h) ")
if cevap == "e" or cevap == "E":
    print("Evet")  # hata çıkıyor çünkü or dan sonraki e için cevap == koymamız lazımdı


for i in range(2, 11, 4):
    print(i)# bence 2, 6 ve 10 yazılır.


x = 0
while x < 10:
    x += 4
print(x) # bence ekrana 12 yazar


batarya = int(input("Batarya seviyenizi giriniz: "))
if batarya >= 90:
    print("Tam dolu") 
elif batarya > 20:
    print("Uçabilir")



ruzgar = str(input("Rüzgar Var mı  (e/h)"))
batarya >= 50 and (ruzgar == "h" or ruzgar == "H") #bence bu durumda ruzgarlar karışabilir yani andden sonraki tarafı parantez içine almak en mantıklısı olur.
