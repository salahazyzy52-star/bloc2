v = int(input("Donner le volume en m3 : "))

if v > 0 and v <= 6:
    prix = v * 2

elif v <= 20:
    prix = (6 * 2) + ((v - 6) * 5)

elif v > 20:
    prix = (6 * 2) + (14 * 5) + ((v - 20) * 8)

else:
    prix = 0
    print("Le volume est invalide")

if v > 0:
   print("Le prix est :", format(prix, ".2f"), "DH")