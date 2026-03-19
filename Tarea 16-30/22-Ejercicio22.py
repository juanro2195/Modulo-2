#Ejercicio22

disponibilidad = {
    "AV101": 5,
    "LA220": 2,
    "CM330": 10
}

solicitudes = (
    ("AV101", 2),
    ("LA220", 3),
    ("CM330", 4),
    ("AV101", 4),
    ("XX999", 1)
)

resultado = {
    "confirmados": [],
    "en_espera": []
}

for solicitud in solicitudes:
    vuelo = solicitud[0]
    cantidad = solicitud[1]

    if vuelo in disponibilidad:
        if disponibilidad[vuelo] >= cantidad:
            disponibilidad[vuelo] = disponibilidad[vuelo] - cantidad
            resultado["confirmados"].append((vuelo, cantidad))
        else:
            resultado["en_espera"].append((vuelo, cantidad))
    else:
        resultado["en_espera"].append((vuelo, cantidad))

print(resultado)
