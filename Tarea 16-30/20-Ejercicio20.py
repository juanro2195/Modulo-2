#Ejercicio20
lista = ["A1", "B2", "A1", "C3", "B2", "A1", "D4"]

conteos = {}
duplicados = {}

for elemento in lista:
    if elemento in conteos:
        conteos[elemento] = conteos[elemento] + 1
    else:
        conteos[elemento] = 1

for clave in conteos:
    if conteos[clave] > 1:
        duplicados[clave] = (conteos[clave],)

print(duplicados)
