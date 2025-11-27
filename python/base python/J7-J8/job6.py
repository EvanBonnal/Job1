def note(n):
    if n >=0 and n <= 100:
        if n % 5 == 3:
            n += 2
            print(f"note arrondi a {n}")
        elif n % 5 == 4:
            n += 1
            print(f"note arrondi a {n}")

        if n < 40:
            print("test echoué")
        elif n >= 40 and n <= 100:
            print("test reussie")
    else:
        print("erreur de saisie")

nbr = int(input("note eleve allant de 0 à 100: "))
note(nbr)