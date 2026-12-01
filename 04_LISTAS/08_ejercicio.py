cantidad = int(input("Cantidad de elementos: "))

lista1 = []
print("\nLista 1:")
for i in range(cantidad):
 num = int(input("Numero: "))
 lista1.append(num)

lista2 = []
print("\nLista 2:")
for i in range(cantidad):
 num = int(input("Numero: "))
 lista2.append(num)

combinada = lista1 + lista2

print("\nLista combinada:\n")
for num in combinada:
 print(num)