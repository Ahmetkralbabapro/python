ucus = {"mod": "AUTO", "irtifa": 30, "batarya": 76}
print(ucus) #direk sözlüğü yazıyor
print(len(ucus)) #3 yazar
print(ucus["batarya"],ucus["mod"]) # 76 ve auto yazar
#print(ucus["hiz"])# keyerror veriyor

ucus["hiz"] = 21
print(ucus)

ucus["irtifa"] = 12
print(ucus)

silinecek = input("Silinecek Şeyi Girin. ")
if silinecek in ucus:
    del ucus[silinecek]
    print("Silindi ")
    print(ucus)
else:
    print("Böyle bir bilgi yok. ")

print("mod" in ucus) # bence true
print("AUTO" in ucus) # bence false
print("Mod" in ucus) # bence false

for anahtar in ucus:
    print(anahtar, ":", ucus[anahtar])

for anahtar,deger in ucus.items():
    print(f"{anahtar} : {deger}")

x = input("Kontrol için ver bana? ")
if x in ucus:
    print("Evet içinde. ")
else:
    print("Hayır içinde değil. ")