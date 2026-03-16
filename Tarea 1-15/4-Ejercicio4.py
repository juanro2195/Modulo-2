#Ejercicio4
numero = int(input(f"Ingrese un numero entero-->"  ))                
es_primo = True          
if numero < 2:             
    es_primo = False
else:
    for divisor in range(2, numero):
        if numero % divisor == 0:   
            es_primo = False
            print(f"Es divisor con el numero: {divisor}")        
            break                   

print(f"¿Es primo? {es_primo}")


#Otro modo
if numero < 2:       
    es_primo = False
else:
    divisor = 2
    while divisor < numero:       
        if numero % divisor == 0: 
            es_primo = False
            print(f"Es divisor con el numero: {divisor}")     
            break                 
        divisor += 1

print("¿Es primo?", es_primo)