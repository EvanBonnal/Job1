def triangle(n):
    space_out = n - 1
    space_int = 0
    i=0
    for i in range(0 , n):
        if i == 0:
            print(space_out*" ", "/\\")
            space_out -= 1
        elif i != n-1:
            print(space_out*" ", "/",  space_int*" ","\\")
            space_out -= 1
            space_int += 2
        else:
            print(space_out*" ", "/",  space_int*"_","\\")

nbr = int(input("Saisir le nombre des lignes : "))
triangle(nbr)