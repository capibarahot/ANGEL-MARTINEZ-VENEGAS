#Defenir texto base con {}
plantilla = "|nombre|{}|edad|{}|peso|{:.2f}"
nombre = "Luis"
edad = 16
peso = 65
expresion = plantilla.format(nombre, edad, peso)
print(expresion)