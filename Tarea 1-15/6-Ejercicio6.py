#Ejercicio6
registro = [("Ana", 85), ("Luis", 55), ("María", 70), ("Pedro", 40)]

resultados = {}   

for nombre, nota in registro:     
    if nota >= 50:
        estado = "Aprobado"
    else:
        estado = "Reprobado"

    resultados[nombre] = [nota, estado]   
print(resultados)