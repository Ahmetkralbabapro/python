noktalar = ["Kalkış", "WP1", "WP2", "İniş"]
print(noktalar)#hepsini yazdırıcak
print(len(noktalar))#uzunluğunu söyleyecek
print(noktalar[0],noktalar[2],noktalar[-1])#kalkış,wp2 ve iniş yazacak
#print(noktalar[4])#hata verecek IndexError
noktalar.append("WP3")
noktalar.remove("WP1")
print(noktalar)
#noktalar.remove("wp9") #ValueError: list.remove(x): x not in list
#print(noktalar)

silinecek = "WP2"
if silinecek in noktalar:
    noktalar.remove(silinecek)
    print("Silindi")
else:
    print("Bu nokta listede yok")

print("WP2" in noktalar)#bence true vercek
print("wp2" in noktalar)# bence false vericek çünkü küçük yazılmış

irtifalar = [10, 25, 30, 20]
toplam = 0
for irtifa in irtifalar:
    toplam += irtifa
    print(irtifa)
ort = toplam / len(irtifalar)
print("Ortalamanız = ",ort)
x = (input("Görevde Varmı Kontrol? Nokta adı girin? "))
if x in noktalar:
    print("Görevde var")
else:
    print("Görevde yok")
for nokta in noktalar:
    print(f"{nokta} noktasına gidiliyor.")

enyuksek = 0
for irtifa in irtifalar:
    if irtifa > enyuksek:
        enyuksek = irtifa
print(enyuksek)