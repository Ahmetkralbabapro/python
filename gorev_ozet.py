nokta = int(input("Kaç Görev Noktası Var? "))
noktaplus = 0
for i in range(1,nokta+1):
    noktagor = input(f"{i}. Noktada hedef görüldü mü?  (e/h)")
    if noktagor == "e" or noktagor == "E":
        noktaplus += 1
    elif noktagor == "h" or noktagor == "H":
        continue
    else:
        print("Geçerli bir Cevap Giriniz. ")
        while True:
            tekrarsoru = input(f"Tekrar Cevap Giriniz {i}. Noktada Hedef Varmı (e/h)")
            if tekrarsoru == "e" or tekrarsoru == "E":
                noktaplus += 1
                break
            elif tekrarsoru == "h" or tekrarsoru == "H":
                break
            else:
                continue

print(f"{nokta} Noktanın {noktaplus}'ı Görüldü. ")
        
