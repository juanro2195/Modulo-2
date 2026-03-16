#Ejercicio10
texto = "hola Juan hola Joe mundo Daniel programacion"
ignoradas = ("hola", "Daniel")


palabras = texto.split()

frecuencias = {}   

for palabra in palabras:
    if palabra not in ignoradas:     
        if palabra in frecuencias:  
            frecuencias[palabra] += 1
        else:                        
            frecuencias[palabra] = 1

print(frecuencias)
