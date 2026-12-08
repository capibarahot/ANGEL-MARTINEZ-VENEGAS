import sys
import math
if len (sys.argv) !=2:
    sys.exit("Uso: python Ejercicio9.py NUMERO")
numero= float(sys.argv[1])
resultado=math.sqrt(numero)
print(f"la raiz cuadrada de {numero} es {resltado}")