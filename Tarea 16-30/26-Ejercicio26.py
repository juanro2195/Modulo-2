#Ejercicio26

monto = 385
tupla_denominaciones = (100, 50, 20, 10, 5)

desglose = {}

for billete in tupla_denominaciones:
    if monto >= billete:
        cantidad = monto // billete
        monto = monto - (cantidad * billete)
        desglose[billete] = cantidad

print(desglose)
6