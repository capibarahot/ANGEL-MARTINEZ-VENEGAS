from edades import validar_edad

for edad in (0, 120, 121):
    try:
        print(validar_edad(edad))
    except ValueError as error:
        print(error)

# Resultados obtenidos:
# - Con 0: Devuelve 0 (es válido porque 0 <= 0 <= 120 es verdadero).
# - Con 120: Devuelve 120 (es válido porque 0 <= 120 <= 120 es verdadero).
# - Con 121: Lanza ValueError ("La edad debe estar entre 0 y 120") al superar el límite superior.