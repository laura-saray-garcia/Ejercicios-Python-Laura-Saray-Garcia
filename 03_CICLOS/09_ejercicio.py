#numero primo
numero = int(input("ingrese un numero"))

contador = 0

for i in range(1, numero + 1):
    if numero % i == 0:
        contador = contador + 1

    if contador ==2:
        print("es primo")
    else:
        print("no es primo")
