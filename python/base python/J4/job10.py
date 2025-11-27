def verif_nbr(nbr):
    if nbr >= 0:
        if nbr % 2 == 0:
            print("Pair")
        elif nbr % 2 == 1:
            print("Impair")
    else:
        print("saisie incorrect")

for i in range(3):
    nbr = int(input("nombre positif {} /3 : ".format(i+1)))
    verif_nbr(nbr)
