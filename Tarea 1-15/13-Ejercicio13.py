#Ejercicio13
servidores = {
    "S1": 16,
    "S2": 8,
    "S3": 32
}

tareas = [
    ("Backup", 10),
    ("IA", 20),
    ("Web", 4),
    ("DB", 8)
]

asignaciones = {
    "S1": [],
    "S2": [],
    "S3": []
}

for nombre_tarea, ram_necesaria in tareas:
    for servidor in servidores:
        if servidores[servidor] >= ram_necesaria:
            asignaciones[servidor].append(nombre_tarea)
            servidores[servidor] -= ram_necesaria
            break
print(asignaciones)