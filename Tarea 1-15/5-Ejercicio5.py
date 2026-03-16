#Ejercicio5
edades = [5, 17, 18, 25, 60, 80]   
categoria = []    

for edad in edades:                
    if edad < 18:
        categoria.append("Menor")
    elif edad < 60:
        categoria.append("Adulto")
    else:
        categoria.append("Mayor")

print(categoria)
