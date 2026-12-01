precio = int(input("ingrese el valor de su compra"))

descuento = 10 / 100
calcular = descuento * precio
total = precio - calcular 

while True:
    if precio >= 500000:
        print("el valor de su compra es de", precio, " clasifica para el descuento")
        print("valor total con el descuento:", total)
    else:
        print("el valor de su compra es de", precio, "no clasifica para el descuento, para que clasifique al descuento tiene que ser con un valor superior a 500000")
    
    break 


