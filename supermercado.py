precio = 2000
continuar = True
while continuar:
    cantidad = int(input("cuantos panes te llevas? "))

    if cantidad > 30:
        total = (precio*cantidad) 
        total_descuento = total *0.15
        print(f"Tu total es {total} pero con el descuento pagas solo {total- total_descuento}")
        break
    if cantidad > 15:
        total = (precio*cantidad) 
        total_descuento = total *0.5
        print(f"Tu total es {total} pero con el descuento pagas solo {total- total_descuento}")

        if precio < 50000:
            total_descuento= (precio*cantidad) + 5000