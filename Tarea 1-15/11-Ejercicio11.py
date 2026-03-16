#Ejercicio11
carrito = [
    {"nombre": "Laptop", "precio": 1000, "categoria": "Electrónica"},
    {"nombre": "Camisa", "precio": 30, "categoria": "Ropa"},
    {"nombre": "Mouse", "precio": 20, "categoria": "Electrónica"}
]

cliente = ("VIP", True)

total_final = 0
comprados = []

for producto in carrito:
    precio = producto["precio"]
    categoria = producto["categoria"]

    # Descuento por categoría
    if categoria == "Electrónica":
        precio *= 0.95      # 5% de descuento
    elif categoria == "Ropa":
        precio *= 0.92      # 8% de descuento

    # Descuento por tipo de cliente
    if cliente[0] == "VIP" and cliente[1] == True:
        precio *= 0.90      # 10% adicional

    total_final += precio
    comprados.append(producto["nombre"])

resultado = (total_final, comprados)

print(resultado)
