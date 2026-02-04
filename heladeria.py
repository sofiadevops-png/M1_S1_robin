print("Chocolate - 4.000")
print("Vainilla - 3.500")

precios = {"chocolate": 4000, "vainilla": 3500}

while True:
    sabor = input("Selecciona el sabor que deseas: ").lower()

    if sabor in precios:
        total = precios [sabor]
        topping = input("Desea añadir un topping?: si/no").lower()
        if topping == "si":
            total += 1000
        print(f"El valor a pagar es: {total}")
        break
    else: print("Sabor no disponible")