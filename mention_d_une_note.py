note = float(input("enter un note :"))
if note < 0 or  note > 20 :
    print("note invalide")
elif note >= 16 :
    print("une mention très bien")
elif note >= 14 :
    print("une mention bien")
elif note >= 12 :
    print("une mention assez bien")
elif note >= 10 :
    print("une mention passable")
else :
    print("non admis")
    