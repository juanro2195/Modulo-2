#Ejercicio9
empleados = [
    ("Ana", 38, 10),
    ("Luis", 45, 12),
    ("María", 50, 15),
    ("Pedro", 40, 11)
]

nomina = {} 

for nombre, horas, tarifa in empleados:
    if horas > 40:
        horas_normales = 40
        horas_extras = horas - 40
        pago = (horas_normales * tarifa) + (horas_extras * tarifa * 1.5)
    else:
        pago = horas * tarifa

    nomina[nombre] = pago

print(nomina)
