def cevapal(soru):
    while True:
        cevap = input(soru)   
        if cevap == "e" or cevap == "E":
             return True
        elif cevap == "H" or cevap == "h":
             return False
        else:
             print("Geçersiz Cevap")

nokta = int(input("Kaç Görev Noktası Var? "))
noktaplus = 0
for i in range(1,nokta+1):
     if cevapal(f"{i}. Hedef Görüldümü? "):
          noktaplus += 1
print(f"{nokta} Noktanın {noktaplus}'ı Görüldü. ")
        
