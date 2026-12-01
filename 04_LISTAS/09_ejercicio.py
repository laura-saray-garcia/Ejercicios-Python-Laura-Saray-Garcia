cantidad = int(input("Cantidad de numeros: "))
lista = []

for i in range(cantidad):
 num = int(input("Numero: "))
 lista.append(num)

mayor = max(lista)

segundo = None
for num in lista:
  if num != mayor:
    if segundo is None or num > segundo:
      segundo = num

print("El segundo numero mayor es:", segundo)