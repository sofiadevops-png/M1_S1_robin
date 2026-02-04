print("Bienvenidos a la libreria el saber")

libro = 25000
descuento_estudiante = 0.85
descuento_cupon = 0.90

estudiante = input("Eres estudiante? si / no" ).lower( )
if estudiante == "si":
    precio_final = libro *  0.15
    print(f"El precio final es: {precio_final:,.0f}")

    cupon = input("Si tienes el cupon disponible copia la clave" ).lower( )
    if cupon == "libro10":
        precio_final = libro *  0.10
        print(F"El precio a pagar es: {precio_final:,.0f}")