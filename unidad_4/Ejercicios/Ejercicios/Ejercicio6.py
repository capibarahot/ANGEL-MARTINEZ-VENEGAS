"""CREAR UN ARCHIVO Y ABRIRLO ANTES DE ENTRAR AL TRY"""
archivo=open("registro.txt","w",encoding="utf-8")
try:
    archivo.write("Inicio de secion \n")
finally:
    archivo.close
print(archivo.closed)