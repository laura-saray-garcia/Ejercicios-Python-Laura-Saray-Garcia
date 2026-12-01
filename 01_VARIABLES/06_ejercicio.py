segundos  = int(input("ingrese los segundos que quiere convertir en horas"))
minutos = segundos // 60
segunods_restantes = minutos % 60
horas = minutos // 60
minutos_restantes = horas % 60
print("los", segundos, "segunods equivalen a:", horas, "horas y", minutos, "minutos" )