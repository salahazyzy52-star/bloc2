prix_au_compteur =float(input("entrer le prix au compteur :"))
heure = float(input("entrer l'heure entre 0 et 23 :"))
if heure >=24 :
    print("heure invalide")
elif heure >= 20 and heure < 24:
    payer = prix_au_compteur * 1.5
    print("le prix à payer est :", payer)
else :
    payer = prix_au_compteur
    print("le prix à payer est :", payer)
