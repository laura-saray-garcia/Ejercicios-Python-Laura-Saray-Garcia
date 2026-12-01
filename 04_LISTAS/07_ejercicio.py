cantidad = int(input("Cantidad de numeros: "))

lista = []

for i in range(cantidad):
 num = int(input("Numero: "))
 lista.append(num)

ordenada = []

while len(list)>0:
 menor = lista [0]
 for num in lista:
   if num < menor:
    ordenada.append(menor)
    lista.remove(menor)

print("\nLista ordenada:\n")
for num in ordenada:
 print(num)
