#Ejercicio28
lista_diccs = [
    {"usuario": "ana", "monto": 500, "ubicacion": "local"},
    {"usuario": "carlos", "monto": 1500, "ubicacion": "local"},
    {"usuario": "maria", "monto": 200, "ubicacion": "extranjero"},
    {"usuario": "juan", "monto": 3000, "ubicacion": "extranjero"}
]

bloqueados = []

for transaccion in lista_diccs:
    usuario = transaccion["usuario"]
    monto = transaccion["monto"]
    ubicacion = transaccion["ubicacion"]

    if monto > 1000 or ubicacion == "extranjero":
        bloqueados.append(usuario)

print(bloqueados)
