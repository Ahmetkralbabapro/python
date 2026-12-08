hedefirtifa = int(input("Hedef İrtifa Nedir?  "))
irtifa = 0
batarya = 100
while True:
    if hedefirtifa == irtifa:
        print(f"Hedef İrtifaya Ulaşıldı! İrtifanız:{irtifa} Batarya:{batarya} ")
        break
    elif hedefirtifa < irtifa:
        print(f"İrtifanız Hedef İrtifayı Geçti Sonlandırılıyor: İrtifa:{irtifa}")
        break
    elif batarya < 30:
        print("Batarya güvenli seviyeden düştü. Tırmanma durduruldu. ")
        break
    else:
        print(f"Bataryanız {batarya} İrtifa {irtifa}")
        batarya += -10
        irtifa += 5
        
