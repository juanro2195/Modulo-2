#Ejercicio17
tupla_numeros = (5, -3, 4, 0, 7)
resultados = []   

for numero in tupla_numeros:
    if numero >= 0:   
        factorial = 1

        
        for i in range(1, numero + 1):
            factorial = factorial * i

        info = {
            "numero": numero,
            "factorial": factorial
        }

        resultados.append(info)

print(resultados)
