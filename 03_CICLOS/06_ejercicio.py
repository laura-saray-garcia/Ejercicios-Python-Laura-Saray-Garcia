#conteo de numeros positivos y negativos
cantidad = int(input("¿cuantos numeros quiere ingresar?"))

positivos = 0
negativos = 0
ceros = 0

for i in range (cantidad):
    numeros = int(input("numeros:"))

    if numeros > 0:
        positivos = positivos + 1
        
    elif numeros < 0:
        negativos = negativos + 1
        
    else:
        ceros = ceros + 1
        

print("positivos", positivos)
print("negativos", negativos)
print("ceros", ceros)