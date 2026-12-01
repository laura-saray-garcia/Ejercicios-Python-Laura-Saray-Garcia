producto = int(input("ingrese el valor del producto"))
descuento = int(input("ingrese el porcentaje que desa aplicar"))

calculador_porcentaje = descuento / 100
descuento_calculado = producto * calculador_porcentaje
total = producto - descuento_calculado

print("su producto cuesta", producto, "el descunento aplicado es de:", descuento_calculado,)
print("el precio final es de:", total)