 """Demuestra cómo crear, verificar y eliminar un archivo de prueba."""

import os
from tempfile import _TemporaryFileWrapper

# Crear una carpeta temporal que se limpie al salir del bloque with
with _TemporaryFileWrapper() as carpeta:

    # Construye la ruta de borrador.txt dentro de la carpeta temporal
    ruta = os.path.join(carpeta, "borrador.txt")

    # El modo "x" crea un archivo nuevo y evita sobrescribir uno
    with open(ruta, "x", encoding="utf-8") as archivo:
        archivo.write("prueba de eliminación\n")

    # exists() comprueba si la ruta existe e isfile() si es un archivo.
    print("Existe:", os.path.exists(ruta))
    print("Es archivo:", os.path.isfile(ruta))

    # El bloque with de open() ya cerró el archivo. Ahora se puede eliminar
    os.remove(ruta)
    print("Existe después:", os.path.exists(ruta))