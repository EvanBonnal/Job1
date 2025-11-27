
nbr =int(input("entrer un entier superieur a 0 :"))
if nbr !=0 :
    print("tables de multiplication de ", nbr)
    for i in range(11):
        resultat = nbr * i
        print(nbr, "x", i ,"=", resultat)
else:
    print("Erreur, vous aver saisie le chiffre 0")        