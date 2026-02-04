dias = int(input("Cuantos dias has entrenado esta semana? "))

if dias < 0:
    print("No puedes ingresar valores negativos")

if dias > 7:
    print("Una semana no tiene mas de 8 dias")

if 4 <= dias < 8 :
    print("¡Excelente disciplina!, ganaste 1 punto de energía")

elif 2 <= dias <= 3:
    print("Bien, pero puedes dar más")

elif 0 <= dias <= 1:
    print("No aflojes, tú puedes mejorar")