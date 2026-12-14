def say(liste):
    frekans = {}
    for i in liste:
        if i in frekans:
            frekans[i] += 1
        else:
            frekans[i] = 1
    return frekans

def encokgorulen(liste):
    encokno = None
    encokadet = 0
    for numara,adet in say(liste).items():
        if adet > encokadet:
            encokadet = adet
            encokno = numara
    return encokno       

"""def enbuyuk(liste):
    enyuksek = 0
    for x in liste:
        if x > enyuksek:
            enyuksek = x
    print("En Yüksek Sayı:",enyuksek)"""

#print(say([12,12,12,31,31,31,31,42,42,32,41,31]))
#enbuyuk([12,12,12,31,31,31,31,42,42,32,41,31])
print(encokgorulen([12,12,12,31,31,31,31,42,42,32,41,31,42,42,42,42]))
print(encokgorulen([31, 31, 31, 12]))
print(encokgorulen([12, 7, 12]))
print(encokgorulen([]))
print(say([12, 7, 12]) == {12: 2, 7: 1})# bence true
print(say([12, 7, 13,13]) == {12: 1, 7: 1,13:2})# bence true
print(say([12, 7, 12,12,13]) == {12: 3, 7: 1,13:1})# bence true
print(say([]) == {})
