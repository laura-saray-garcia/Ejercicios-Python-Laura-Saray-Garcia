cantidad = int(input("Cantidad de palabras: "))
palabras = []

for i in range(cantidad):
 palabra = input("Palabra: ")
 palabras.append(palabra)

print("\nLista invertida:\n")
for palabra in reversed(palabras):
 print(palabra)
