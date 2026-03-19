#Ejercicio30
mensaje = "python"
filas = 3
cols = 4

matriz = []
coordenadas = []

indice = 0
relleno = "x"

for f in range(filas):
    fila_actual = []

    for c in range(cols):
        if indice < len(mensaje):
            fila_actual.append(mensaje[indice])
            coordenadas.append((f, c))
            indice += 1
        else:
            fila_actual.append(relleno)

    matriz.append(fila_actual)

resultado = {
    "matriz": matriz,
    "coordenadas": coordenadas
}

print(resultado)
