entradas = ("12", "doce", "0", "101", "25", " 8 ", "3.5", "1", "100")

total_piezas = 0
entradas_aceptadas = 0

for texto in entradas:
    print(f"Entrada: {texto}")
    try:
        numero = int(texto)

        if numero < 1 or numero > 100:
            print("Rechazada por cantidad fuera de rango")
        else:
            print("Aceptada")
            total_piezas += numero
            entradas_aceptadas += 1

    except ValueError:
        print("Rechazada por formato")

    print("Fin del intento")

print("Total de piezas:", total_piezas)
print("Entradas aceptadas:", entradas_aceptadas)