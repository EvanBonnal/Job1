def tapis(n):
    for i in range(n+2):
        if i == 0 or i == n+1:
            print("+" + "-"*n + "+")
        else:
            dièses_gauche = n - i
            dièses_droite = i - 1
            print("|" + "#"*dièses_gauche + " " + "#"*dièses_droite + "|")

tapis(10)

