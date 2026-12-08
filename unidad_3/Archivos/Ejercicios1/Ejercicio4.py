#Ejemplo con x crear un archivo nuevo, si el archivo
#ya existe se genera un error
try:
    with open("grupo_nuevo.txt","x", encoding="utf-8") as archivo:
        archivo.write("hola queridos alumnos del 305\n")
        archivo.write("selos va a cargar la vrg\n")
        print("archivo creado")
except FileExistsError:
    print("El archivo ya existe")