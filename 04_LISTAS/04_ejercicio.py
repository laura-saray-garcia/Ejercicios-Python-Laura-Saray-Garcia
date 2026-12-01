cantidad = int(input("Cantidad de numeros: "))
lista = []

for i in range(cantidad):
 num = int(input("Numero: "))
 lista.append(num)

buscar = int(input("Numero a buscar: "))

if buscar in lista:
 posicion = lista.index(buscar)
 print(f"El numero {buscar} se encuentra en la posicion {posicion}.")
else:
 print(f"El numero {buscar} no se encuentra en la lista.")