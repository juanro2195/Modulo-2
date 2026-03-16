#Ejercicio8
datos = [
    {"dia": "Lunes", "temp": 30},
    {"dia": "Martes", "temp": 28},
    {"dia": "Miércoles", "temp": 32},
    {"dia": "Jueves", "temp": 27},
    {"dia": "Viernes", "temp": 31},
    {"dia": "Sábado", "temp": 29},
    {"dia": "Domingo", "temp": 33}
]

suma = 0
for registro in datos:
    suma += registro["temp"]

promedio = suma / len(datos)

superiores = [] 

for registro in datos:
    if registro["temp"] > promedio:
        superiores.append((registro["dia"], registro["temp"]))

print("Promedio semanal:", promedio)
print("Días con temperatura superior al promedio:", superiores)
