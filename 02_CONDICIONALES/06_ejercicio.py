año = int(input("digite año"))

while True:
    if año % 400 == 0:
        print("el año", año, "es año bisiesto")
    elif año % 4 == 0:
        print("el año,", año, "es bisisesto")
    else:
        print("el año", año, "no es bisiesto")

    break
