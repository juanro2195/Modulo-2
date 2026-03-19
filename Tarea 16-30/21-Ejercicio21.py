#Ejercicio21
agenda = {
    "Carlos": {"telefono": "555-1234"},
    "Carmen": {"correo": "carmen@mail.com"},
    "Ana": {"telefono": "555-9876"},
    "Camilo": {"telefono": "555-0000"},
    "Cristian": {"telefono": "555-1111"}
}

inicial = "C"
resultados = []

for nombre in agenda:
    if nombre.startswith(inicial):
        info = agenda[nombre]
        if "telefono" in info:
            resultados.append((nombre, info["telefono"]))

print(resultados)
