
cantidad = int(input("Cantidad de calificaciones: "))
notas = []

for i in range(cantidad):
 nota = float(input("Calificacion: "))
 notas.append(nota)

promedio = sum(notas) / cantidad
print(f"Promedio: {promedio:.2f}")

