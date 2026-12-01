#suma de numeros impares
N = int(input("ingrese un numero"))

suma = 0

for i in range (1, N + 1):
     if i % 2 == 1:
        suma = suma + i
print("la suma de los numeros impares es:", suma)