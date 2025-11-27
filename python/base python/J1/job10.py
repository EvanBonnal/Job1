montant_initial = 20000     
taux = 5

gain_annuel = montant_initial * (taux / 100)
print("Gain annuel :", gain_annuel, "€")

montant_initial += 5000   #ajout de 5000€
taux += 2  # augmentation du taux de 2%

nouveau_gain1 = montant_initial * (taux / 100)
print("Nouveau gain annuel :", nouveau_gain1, "€")
input("Appuyer sur entrer pour passer a la suite")

montant_initial -= 10 / 100   # retrait de 10%
taux -= 1                     #diminution du taux de 1%
nouveau_gain2 = montant_initial * (taux / 100)
print("Nouveau gain annuel ", nouveau_gain2, "€")
