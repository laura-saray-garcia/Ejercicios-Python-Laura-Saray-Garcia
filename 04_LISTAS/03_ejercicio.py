cantidad = int(input("Cantidad de numeros: "))
pares = 0
impares = 0

for i in range(cantidad):
 num = int(input("Numero: "))
 if num % 2 == 0:
   pares = pares + 1
 else:
   impares = impares + 1

print("Pares:", pares)
print("Impares:", impares)
