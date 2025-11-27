def cesar(texte):
    resultat = ""

    for caractere in texte:
        if 'a' <= caractere <= 'z':
            nouveau = ord(caractere) + 3
            if nouveau > ord('z'):
                nouveau = nouveau - 26
            resultat += chr(nouveau)

        elif 'A' <= caractere <= 'Z':
            nouveau = ord(caractere) + 3
            if nouveau > ord('Z'):
                nouveau = nouveau - 26
            resultat += chr(nouveau)

        else:
            resultat += caractere  # caractères non alphabétiques inchangés

    return resultat

message = "Aa Zz"
print(cesar(message))