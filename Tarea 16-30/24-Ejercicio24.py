#Ejercicio24
estado_actual = {
    "limpiar": "pendiente",
    "estudiar": "en progreso",
    "comprar": "pendiente"
}

reportes_tupla = (
    ("limpiar", "completada"),
    ("estudiar", "completada"),
    ("pasear", "pendiente")
)

for reporte in reportes_tupla:
    tarea = reporte[0]
    nuevo_estado = reporte[1]

    if tarea in estado_actual:
        estado_actual[tarea] = nuevo_estado

print(estado_actual)
