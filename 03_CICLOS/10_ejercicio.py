#numero de fibonacci
cantidad = int(input("¿cuantos terminos desea ingresar?"))

a = 0
b = 1

for i in range (cantidad):
    print(a, end = "")
    c = a + b
    a = b
    b = c
