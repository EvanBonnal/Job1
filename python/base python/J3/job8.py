a = int(input("longeur a ? "))
b = int(input("longeur b ? "))
c = int(input("longeur c ? "))
verif = False

if a < b + c and b < a + c and c < a + b:
    print("Le triangle a = {}, b = {} et c = {} est constructible. ".format(a, b, c))
    verif = True

else:
    print("Le triangle a = {}, b = {} et c = {} n'est pas constructible, veuillez entrer de nouveaux côtés. ".format(a, b, c))
    
 
isocele = a == b or b == c or c == a
rectangle = a * a + b * b == c * c or b * b + c * c == a * a or c * c + a * a == b * b

if verif == True:         
    if a == b == c:
        print("Ce triangle est équilatéral. ")
     
    elif isocele and rectangle:
        print("Ce triangle est rectangle isocèle. ")
    
    elif isocele:
        print("Ce triangle est isocèle. ")

    elif rectangle:
        print("Ce triangle est rectangle. ")
        
    else:
        print("Ce triangle est quelconque. ")
    
