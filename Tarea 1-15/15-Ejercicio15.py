#Ejercicio15
ids = ["AA-BB-123", "CC-DD-999", "AA-CC-555", "XX-BB-111"]

base = {
    "AA": "Finanzas",
    "BB": "Tecnología",
    "CC": "Recursos Humanos",
    "DD": "Logística"
}

resultado = []   

for codigo in ids:
    partes = codigo.split("-")

   
    if len(partes) == 3:
        dep = partes[0]
        tipo = partes[1]
        numero = partes[2]

        metadatos = {}

        
        if dep in base:
            metadatos["departamento"] = base[dep]
        else:
            metadatos["departamento"] = "Desconocido"

        if tipo in base:
            metadatos["tipo"] = base[tipo]
        else:
            metadatos["tipo"] = "Desconocido"

        metadatos["numero"] = numero

        resultado.append((codigo, metadatos))

    else:
        resultado.append((codigo, {"error": "Formato inválido"}))

print(resultado)
