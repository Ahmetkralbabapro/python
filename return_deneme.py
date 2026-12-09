"""def topla_print(a,b):
    print(a+b)
def topla_return(c,d):
    return c+d

x = topla_print(2,3)
y = topla_return(2,3)
print("x: ",x) # bence hiiçbişey çıkmicak çünkü print yazıyor
print("y: ",y) # bence y 5 çıkkacak çünkü return var
print(topla_return(2, 3) * 10)
print(topla_print(2, 3) * 10)# sorun çıkıyor çünkü topla print bir sayı değil

def deneme():
    print("A")
    return 5
    print("B")

print(deneme()) # b çıkmıyor çünkü 5 break gibi bitiriyor ve 5 değerini atfediyor.

def ucabilir_mi(batarya):
    if batarya > 20:
        return True
    else:
        return False

if ucabilir_mi(50):
    print("KALKIŞ SERBEST ")"""


def cevapal(soru):
    while True:
        cevap = input(soru)   
        if cevap == "e" or cevap == "E":
             return True
        elif cevap == "H" or cevap == "h":
             return False
        else:
             print("Geçersiz Cevap")

print(cevapal("e=true h=false, e/h?"))