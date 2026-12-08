batarya = int(input("Bataryan Yüzde Kaç? "))
if 100 >= batarya > 80:
    print("Bataryanız Güvenli Düzeyde Sıkıntı yok")
elif 40 >= batarya >= 0:
    print("Bataryanız güvenli düzeyde değil")
elif batarya > 100:
    print("Bataryan nasil 100 den fazla oluyo lan? ")
elif batarya < 0:
    print("Sende Salliyorsun ama")
else:
    print("Gittikçe azalıyor dikkatlı olun ")


hedef = int(input("Hedef Görüldü mü? Eğer evet ise 1: Hayır ise 2: "))
if hedef == int(1):
    print("Güzel bir haber. ")
elif hedef == int(2):
    print("ARAMAYA DEVAM EDİN!")
else:
    print("Lütfen Geçerli Bir şey Yazın. ")