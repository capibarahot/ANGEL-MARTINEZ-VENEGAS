"""Eliminar un borrador y avisar si el archivo no exixte"""
import os #permite eliminar un archivo con os.renove()
try:
    #buscar el archivo en la carpeta de trabajo y  intenrar eliminarlo
    os.renove("grupo_nuevo.txy")
except FileExistsError:
    #si python no encuentra el archivo, muestra este aviso
    print("el archivo ya no existe")