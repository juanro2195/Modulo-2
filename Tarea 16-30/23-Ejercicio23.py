#Ejercicio23
texto = "Hola, mundo! Python es genial."

conteo = {}
lista_tuplas = []

for caracter in texto:
    letra = caracter.lower()

    if "a" <= letra <= "z":
        if letra in conteo:
            conteo[letra] = conteo[letra] + 1
        else:
            conteo[letra] = 1

for clave in conteo:
    lista_tuplas.append((clave, conteo[clave]))

lista_tuplas.sort()

print(lista_tuplas)
