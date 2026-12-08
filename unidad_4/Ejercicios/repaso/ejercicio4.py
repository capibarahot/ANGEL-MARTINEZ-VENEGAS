def convertir_a_metros(texto):
    try:
        centimetros = float(texto)
    except ValueError:
        print("Dato inválido: ingresa un número")
    else:
        metros = centimetros / 100
        print(f"Metros: {metros}")

convertir_a_metros("250")
convertir_a_metros("dos")