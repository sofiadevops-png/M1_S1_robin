menu = 12000
iva = 9.2
si = 3000

almuerzo = input("Deseas añadir bebida a tu almuerzo? si/no ").lower()

if almuerzo == "si":
    total = menu + iva + si
    print(f"El valor que debes pagar es: {total:,.0f} ")

else: 
    total = menu + iva
    print(f"El valor que debes pagar es: {total:,.0f}")