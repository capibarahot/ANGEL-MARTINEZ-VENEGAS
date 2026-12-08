entradas = ("12", "doce", "0", "101", "25", " 8 ", "3.5", "*1", "100")

total_piezas = 0
entradas_aceptadas = 0

for texto in entradas:
    try:
        cantidad = int(texto)

    except ValueError:
        print("Rechazada por formato")

    else:
        if cantidad < 1 or cantidad > 100:
            print("Rechazada por cantidad fuera de rango")
        else:
            print("Aceptada")
            total_piezas += cantidad
            entradas_aceptadas += 1

    finally:
        print("Fin del intento")

print("-------------------------")
print("Total de piezas:", total_piezas)
print("Entradas aceptadas:", entradas_aceptadas)