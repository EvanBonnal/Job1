def moyenne(note1, note2, note3):
    moyenne_etudiant = (note1 + note2 + note3) / 3
    if moyenne_etudiant <= 20 and moyenne_etudiant >= 15:
        print("très bon élève")
    elif moyenne_etudiant <= 14 and moyenne_etudiant >= 11:
        print("bon élève")
    elif moyenne_etudiant <= 10 and moyenne_etudiant >= 8:
        print("élève moyen")
    elif moyenne_etudiant <= 7 and moyenne_etudiant >= 0:
        print("élève devant faire des efforts")

    print(moyenne_etudiant)

moyenne(14,17,13)