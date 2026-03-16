#Ejercicio12
logs = [
    "ERROR: Falló la conexión",
    "WARNING: Memoria baja",
    "ERROR: Archivo no encontrado",
    "INFO: Proceso iniciado",
    "WARNING: Uso de CPU alto"
]

resultado = {
    ("CRITICO"): [],
    ("ADVERTENCIA"): []
}

for linea in logs:
    if "ERROR" in linea:
        resultado[("CRITICO")].append(linea)
    elif "WARNING" in linea:
        resultado[("ADVERTENCIA")].append(linea)

print(resultado)
