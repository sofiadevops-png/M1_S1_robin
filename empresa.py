tecnica = float(input("Ingresa la nota de la prueba técnica (0.0 - 5.0): "))
logica = float(input("Ingresa la nota de la prueba lógica (0.0 - 5.0): "))


if not (0.0 <= tecnica <= 5.0):
    print(" Error: la nota técnica debe estar entre 0.0 y 5.0")
elif not (0.0 <= logica <= 5.0):
    print(" Error: la nota lógica debe estar entre 0.0 y 5.0")
else:

    nota_final = (tecnica * 0.7) + (logica * 0.3)
    print(f"Nota final: {nota_final:,.0f}")


    if nota_final >= 3.0:
        print(" Aprobado")
    elif 2.0 <= nota_final < 3.0:
        print("Revisión")
    else:
        print("Reprobado")