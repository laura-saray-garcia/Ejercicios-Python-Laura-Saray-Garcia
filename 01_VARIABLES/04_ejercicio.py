cantidad= int(input("¿cuantas notas va a ingresar?"))
suma = 0
for i in range (cantidad):
    nota= float(input("ingrese sus notas" + str(i + 1) + ":"))
    suma = suma + nota

promedio= suma / cantidad
print("el promedio de sus notas es:", promedio)