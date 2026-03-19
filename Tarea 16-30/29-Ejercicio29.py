#Ejercicio29
inventario_dicc = {
    "Python Básico": 3,
    "Algoritmos": 2,
    "Bases de Datos": 1
}

transacciones_tupla = (
    ("prestamo", "Python Básico", 0),
    ("prestamo", "Algoritmos", 0),
    ("prestamo", "Algoritmos", 0),
    ("prestamo", "Algoritmos", 0),   # No hay disponibilidad
    ("devolucion", "Python Básico", 2),  # Con retraso
    ("devolucion", "Bases de Datos", 0)
)

total_multas = 0
multa_por_dia = 2

for transaccion in transacciones_tupla:
    tipo = transaccion[0]
    libro = transaccion[1]
    dias_retraso = transaccion[2]

    if libro in inventario_dicc:

        if tipo == "prestamo":
            if inventario_dicc[libro] > 0:
                inventario_dicc[libro] -= 1

        elif tipo == "devolucion":
            inventario_dicc[libro] += 1

            if dias_retraso > 0:
                total_multas += dias_retraso * multa_por_dia

# Convertimos el inventario final a tupla si se requiere
resultado = (inventario_dicc, total_multas)

print(resultado)
