def arrondi():
    L = [22.4, 4.0, 16.22, 9.10, 11.00, 12.22, 14.20, 5.20, 17.50]
    L = sorted([round(x) for x in L])
    return L

arrond = arrondi()
print(arrond)
