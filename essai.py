import math
"""a = float(input("donner un nombre :"))
if (a % 2) == 0 :
    print(" a est un nombre pair ")
else :
    print(" a est un nombre impair")
    
note = float(input("entrer un note :"))
if note >= 10 :
     print("vous avez réussit")
else :
    print("vous avez échoué") """
    
note = float(input("enter un note :"))

if note >= 0 and note <= 20 :
    print("vous avez réussit")
elif note < 0 or note > 20 :
    print("vous avez échoué")
else :
    print("un note invalide")

