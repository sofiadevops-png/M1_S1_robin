while True:
    precio_unidad = 300

    panes = int(input("Igrese la cantidad de panes que desea comprar"))
    total_panes = panes * precio_unidad
    
    if panes <0:
        print("Cantidad invalida")
        continue

    total_sin_descuento = panes * precio_unidad

    if panes <= 20:
        print(f"Usted debera pagar: {total_sin_descuento}")

    elif 20 < panes <= 50:
        total_con_descuento = panes * 0.90
        print(f"La cantidad total a pagar es: {total_con_descuento}")

    elif 50 < panes:
        total_con_descuento = panes * 0.80
        print (f"La cantidad total a pagar es: {total_con_descuento}")
        break
