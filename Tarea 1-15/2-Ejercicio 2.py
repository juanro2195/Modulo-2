#Ejercicio 2
texto = "Juan Rodriguez"      
vocales = "aeiouAEIOU"      
cont = 0                

for caracter in texto:      
    if caracter in vocales:
        cont += 1       

print("Cantidad de vocales:", cont)