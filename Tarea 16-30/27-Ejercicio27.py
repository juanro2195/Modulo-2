#Ejercicio27
lista_tuplas_resultados = [
    ("Cardenales", 2, "Leones", 1),
    ("LCardenales", 3, "Águilas", 2),
    ("Tigres", 1, "Águilas", 4)
]

tabla = {}

for partido in lista_tuplas_resultados:
    e1 = partido[0]
    g1 = partido[1]
    e2 = partido[2]
    g2 = partido[3]

    if e1 not in tabla:
        tabla[e1] = {"puntos": 0, "goles_favor": 0, "goles_contra": 0}

    if e2 not in tabla:
        tabla[e2] = {"puntos": 0, "goles_favor": 0, "goles_contra": 0}

    tabla[e1]["goles_favor"] += g1
    tabla[e1]["goles_contra"] += g2

    tabla[e2]["goles_favor"] += g2
    tabla[e2]["goles_contra"] += g1

    if g1 > g2:
        tabla[e1]["puntos"] += 3
    elif g2 > g1:
        tabla[e2]["puntos"] += 3
    else:
        tabla[e1]["puntos"] += 1
        tabla[e2]["puntos"] += 1

print(tabla)
