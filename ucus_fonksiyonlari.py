def geri_say(baslangic):
    for i in range(baslangic,0,-1):
        print(i)
    print("KALKIŞ!")

def bataryadurumu(batarya1):
    if 100 >= batarya1 > 90:
        print("TAM DOLU ")
    elif 90 >= batarya1 > 20:
        print("UÇABİLİR ")
    elif 20 >= batarya1 >= 0:
        print("Şarj Gerekli ")
    else:
        print("Lütfen Geçerli Bir Rakam Giriniz. ")

bataryadurumu(95)
bataryadurumu(90)
bataryadurumu(50)
bataryadurumu(20)
bataryadurumu(10)

geri_say(5)
geri_say(3)

