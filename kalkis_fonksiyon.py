def kalkis_hazir_mi(batarya,ruzgar):
    if 50 <= batarya <= 100 and (ruzgar == "Hayır" or ruzgar == "hayır" or ruzgar == "Hayir" or ruzgar == "hayir") :
        return True
    else:
        return False

"""x = int(input("Bataryanız Kaç? "))
y = input("Rüzgar Varmı?  Evet/Hayır ")

if kalkis_hazir_mi(x,y):
    print("KALKIŞ")
else:
    print("Kalkış yok")"""

print(kalkis_hazir_mi(80,"hayır")== True)
print(kalkis_hazir_mi(80,"Hayır")== True)
print(kalkis_hazir_mi(10,"Hayır")== False)
print(kalkis_hazir_mi(150,"hayır")== False)
print(kalkis_hazir_mi(50,"hayir")== True)
print(kalkis_hazir_mi(49,"hayır")== False)
print(kalkis_hazir_mi(80,"evet")== False)
        