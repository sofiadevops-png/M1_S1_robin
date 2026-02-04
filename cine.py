while True:
    edad = int(input("Ingresa tu edad por favor: "))

    if edad <0:
        print("Este dato es incorrecto ")
        continue

    elif edad < 5:
        print("Usted puede pasar gratis")

    elif 5 <= edad <= 11:
        precio = 5000
        print(f"Usted debe pagar {precio}")
    elif 12 < edad < 59:
        precio = 8000
        print(f"Usted debe pagar {precio}")
    elif edad >= 60:
        precio = 4000
        print(f"Usted debe pagar {precio}")

    break