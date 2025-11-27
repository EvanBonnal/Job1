def distance_phare(marches, hauteur_cm, passages_par_jour):
    # distance pour un aller-retour (descente + remontée) en cm
    distance_aller_retour_cm = 2 * marches * hauteur_cm

    # distance par jour
    distance_jour_cm = distance_aller_retour_cm * passages_par_jour

    # distance sur une semaine (7 jours)
    distance_semaine_cm = distance_jour_cm * 7

    # conversion en mètres
    distance_semaine_m = distance_semaine_cm / 100

    print(f"Pour {marches} marches de {hauteur_cm} cm, " f"le gardien parcourt {distance_semaine_m:.2f} m par semaine.")
    
distance_phare(120,20,5)
