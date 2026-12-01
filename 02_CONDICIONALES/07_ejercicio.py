

while True:
    print("calculadora basica")
    print("********************")
    print("1. sumar")
    print("2. restar")
    print("3. multiplicar")
    print("4. dividir")
    print("*********************")
    
    opcion = int(input("eliga una opcion:"))

    num1 = int(input("digite el primer numero:"))
    num2 = int(input("digite el segundo numero:"))

    match opcion:

        case 1:
            suma = num1 + num2 
            print("suma total:", suma)

        case 2:
            resta = num1 - num2
            print("resta total:", resta)

        case 3:
            multiplicacion = num1 * num2
            print("multiplicacion total:", multiplicacion)

        case 4:
            division = num1 / num2
            print("division total:", division)

        case _:
            print("opcion no valida")

    break



