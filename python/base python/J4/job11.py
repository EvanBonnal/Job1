def time_to_text(time):
    x = time // 60
    y = time % 60
    print ("{} Heure et {} minutes".format(x,y))

nbr = int(input("minutes en heure : "))
time_to_text(nbr)