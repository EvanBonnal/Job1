nom = "Souris"
prix_unit = 8
inflation = 10
quantite = 10
jeton = 0

for i in range(2):
    #affichage des information
    print(nom)
    print("prix:", prix_unit,"€")
    print("stock:", quantite)
    jeton += 1    #le jeton sert pour la condition

    if jeton == 1:
        ajout = int(input("ajout du stock:")) # ajout par l'utilisateur le stock
        quantite += ajout
        print("inflation de 10 %")
        prix_unit += (inflation / 100)
        print("Mise a jour du produit:")
