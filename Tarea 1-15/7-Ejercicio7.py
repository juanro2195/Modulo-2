#Ejercicio7
productos = [
    (101, "Manzanas", 5),
    (102, "Peras", 20),
    (103, "Leche", 8),
    (104, "Huevos", 50),
    (105, "Pan", 3)
]

reabastecer = {}  

for id_prod, nombre, cantidad in productos:
    if cantidad < 10:              
        reabastecer[id_prod] = nombre

print(reabastecer)