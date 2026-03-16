#Ejercicio 3
P_lista = [3, 10, 7, 25, 1, 18]  
maximo = P_lista[0]               

for numero in P_lista:            
    if numero > maximo:            
        maximo = numero             

print("El valor máximo es:", maximo)