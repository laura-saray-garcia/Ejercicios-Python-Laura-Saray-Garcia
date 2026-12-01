#promedio de notas
cantidad = int(input("¿cuantas notas desea ingresar?"))

suma = 0
for i in range (cantidad):
    nota = float(input("nota:"))

    suma = suma + nota 

promedio = suma / cantidad
print("nota final es:", suma)
