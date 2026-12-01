#suma de los primeros numeros

N = int(input("ingrese un numero"))

suma = 0

for i in range (1, N + 1):
    suma = suma + i

print ("la suma de los primeros", N, "numeros es:", (suma))
