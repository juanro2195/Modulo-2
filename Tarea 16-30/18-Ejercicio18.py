#Ejercicio18

contrasenas = ["python123", "abc", "superclave", "clave2024", "pass", "123456789"]

validas = []
invalidas = []

for clave in contrasenas:
    largo = len(clave) > 8
    numero = False

    for c in clave:
        if "0" <= c <= "9":
            numero = True

    if largo and numero:
        validas.append(clave)
    else:
        invalidas.append(clave)

resultado = {
    "validas": tuple(validas),
    "invalidas": tuple(invalidas)
}

print(resultado)
