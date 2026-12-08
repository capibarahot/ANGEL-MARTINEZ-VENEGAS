"""PROGRAMA QUE CALCULA EL DOBLE DE UN NUMERO"""
texto = input("Nuevo entero:")
try:
    numero= int(texto)
except ValueError:
    print("El dato no es un entero")
else:
    print(f"El doble es {numer*2}")