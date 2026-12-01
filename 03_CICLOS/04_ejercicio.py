#factorial de un numero
N = int(input("ingrese un numero"))

factorial = 1

for i in range (1, N +1):
    factorial = factorial * i
print("el factorial de", N, "es:", factorial)