a = float(input("entrer un nombre :"))
b = float(input("entrer un nombre :"))
if a > 0 and  b > 0 :
    print("le produit est positif")
elif a < 0 and b < 0 :
    print("le produit est positif")
elif a == 0 or b == 0 :
    print("le produit est nul")
else :
    print("le produit est négatif")