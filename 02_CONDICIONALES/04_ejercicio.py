edad = int(input("ingrese su edad"))


while True:
    if edad >= 0 and edad <= 12:
        print("clasificacion: niño")
    elif edad >= 13 and edad <= 17:
        print("clasificacion : adolesente")
    elif edad >= 18 and edad <= 59:
        print ("claasificacion: adulto")
    else:
        print("clasificacion adulto mayor")
    
    break