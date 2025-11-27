def draw_rectangle(width, height) :
    deb = 0
    for i in range(height):
        if deb == 0 or i == height-1:
            print("|","-" * width, "|")
            deb += 1
        else:
            print("|"," " * width, "|")

draw_rectangle(10, 3)