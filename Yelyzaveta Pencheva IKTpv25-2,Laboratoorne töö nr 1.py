täisarv1 = int(input("sisesta esimene täisarv: "))
täisarv2 = int(input("sisesta teine täisarv: "))
summa = (täisarv1 + täisarv2)
vahe = (täisarv1 - täisarv2)
korrutis = (täisarv1 * täisarv2)
print ("summa:", summa)
print ("vahe:", vahe)
print ("korrutis:", korrutis)

nimi = input("Sisesta oma nimi:")
vanus = int(input("Sisesta oma vanus:"))
sünniaasta = (2025 -  vanus)
print ("Sisesta oma nimi:", nimi)
print ("Sisesta oma vanus:", vanus)
print ("Tere!", nimi)
print ("Sinu sünniaasta on ilmest", sünniaasta)


arv1 = int(input("siseste esimene arv (a): "))
arv2 = int(input("sisesta teine arv (b): "))
print("enne vahetamist: a =","b =", arv2)
print("peale vahetamist: b =",arv1, "a =", arv2)

a = int(input("Sisesta esimene arv (a): "))
b = int(input("Sisesta teine arv (b): "))

print(f"Enne vahetamist: a ={a},b = {b}")

a = a + b
b = a - b
a = a - b

print(f"Peale vahetamist: a ={a},b = {b}")


