#Ejercicio14
votos = [
    ("Ana", "Alumno"),
    ("Luis", "Profesor"),
    ("Ana", "Profesor"),
    ("María", "Alumno"),
    ("Luis", "Alumno")
]

puntos = {}   

for candidato, rol in votos:
    
    if rol == "Profesor":
        peso = 2
    else:
        peso = 1

    
    if candidato in puntos:
        puntos[candidato] += peso
    else:
        puntos[candidato] = peso


ganador = ""
max_puntos = 0

for candidato in puntos:
    if puntos[candidato] > max_puntos:
        max_puntos = puntos[candidato]
        ganador = candidato

resultado = (ganador, max_puntos)

print(resultado)
