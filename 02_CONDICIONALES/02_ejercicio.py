num1 = int(input("ingrese un numero"))
num2 = int(input("ingrese otro numero"))
num3 = int(input("ingrese un ultimo numero"))

while True:
    if num1 > num2 and num3:
      print(num1, "es mayor")
    elif num2 > num1 and num3:
      print(num2, "es mayor")
    elif num3 > num2 and num1:
      print(num3, "es mayor")
    else:
      print("los 3 numeros son iguales")
    
    break