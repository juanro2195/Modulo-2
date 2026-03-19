#Ejercicio16
palabras = ["python", "curso", "computadora", "clase", "teclado"]
resultado = {}

for palabra in palabras:
    if len(palabra) > 4:
        inversa = ""
        for letra in palabra:
            inversa = letra + inversa
        resultado[palabra] = inversa

print(resultado)
