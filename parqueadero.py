while True:
    horas = int(input("Cuantas horas estuvo tu vehiculo en el parqueadero?"))

    if horas <= 0:
        print("El valor ingresado es incorrecto")
        continue

    elif 0 < horas <= 5:
        total = horas * 2000
        print(f"El valor a pagar son {total}")
        break

    else:
        total = (horas * 2000) + 5000
        print(f"Deberas pagar {total}")
        break