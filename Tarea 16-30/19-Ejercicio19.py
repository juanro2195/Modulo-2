#Ejercicio19
celsius = [-60, -10, 0, 20, 55, 37]
resultados = []

for c in celsius:
    if c >= -50 and c <= 50:
        f = (c * 9/5) + 32
        resultados.append((c, f))

print(resultados)
