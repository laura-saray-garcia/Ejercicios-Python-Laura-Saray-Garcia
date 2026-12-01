#contador de vocales 
palabra = input("ingrese una palabra")

contador = 0

for letra in palabra.lower ():
    if letra in "aeiou":
        contador = contador + 1 

print("la palabra contiene", contador, "palabras")