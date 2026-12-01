lado1 = int(input("ingrese el primer lado"))
lado2 = int(input("ingrese el segundo lado"))
lado3 = int(input("ingrese el tercer lado"))

if lado1 == lado2 and lado2 == lado3:
    print("el triangulo es equilatero")
elif lado1 == lado2 or lado2 == lado3 or lado3 == lado1:
    print("el triangulo es isoceles")
else:
    print("triangulo escaleno")
