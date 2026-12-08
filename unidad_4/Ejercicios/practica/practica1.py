
try:
    numero1=float(input("ingresa el primer numero"))
    numero1=float(input("ingresa el segundo numero"))
    suma=numero1+numero2
    resta=numero1-numero2
    multiplicacion=numero1*numero2
    division=numero1%numero2
except ValueError:
    print("Debes de ingresar los numeros.")
except ZeroDivisionError:
    print("no 6 puede dividir entre cero.")

else:
    print(f"la es suma:{suma}")
    print(f"la es resta:{resta}")
    print(f"la multiplicacion es {multiplicacion}")
    print(f"la division es {division}")
finally:
    print("el programa esta finalizado")



    