cantidad = int(input("Cantidad de numeros: "))
lista = []

for i in range(cantidad):
 num = int(input("Numero: "))
 lista.append(num)

sin_repetidos = []
for num in lista:
  if num not in sin_repetidos:
    sin_repetidos.append(num)

print("\nLista sin elementos repetidos:\n")
for num in sin_repetidos:
 print(num)