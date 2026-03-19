#Ejercicio25
lista_diccs = [
    {"mensaje": "hola mundo", "prioridad": "alta"},
    {"mensaje": "python es genial", "prioridad": "baja"},
    {"mensaje": "mensaje neutro", "prioridad": "media"}
]

resultado = []

for item in lista_diccs:
    mensaje = item["mensaje"]
    prioridad = item["prioridad"].lower()

    if prioridad == "alta":
        d = 5
    elif prioridad == "baja":
        d = 3
    else:
        d = 1

    cifrado = ""

    for ch in mensaje:
        if "a" <= ch <= "z":
            cifrado += chr((ord(ch) - ord("a") + d) % 26 + ord("a"))
        elif "A" <= ch <= "Z":
            cifrado += chr((ord(ch) - ord("A") + d) % 26 + ord("A"))
        else:
            cifrado += ch

    resultado.append({
        "mensaje_original": mensaje,
        "mensaje_cifrado": cifrado,
        "prioridad": prioridad
    })

resultado = tuple(resultado)

print(resultado)
