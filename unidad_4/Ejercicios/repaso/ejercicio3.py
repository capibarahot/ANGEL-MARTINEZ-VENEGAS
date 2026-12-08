def repartir(total, texto):
    try:
        personas = int(texto)
        if personas == 0:
            raise ZeroDivisionError
        return total / personas
    except ZeroDivisionError:
        print("Debe haber al menos una persona")
    except ValueError:
        print("Escribe un entero...")
    return None


# 1. repartir(20, "5")
# Excepción: Ninguna.
# Devuelve: 4.0
print(repartir(20, "5"))

# 2. repartir(20, "0")
# Excepción: ZeroDivisionError
# Devuelve: None
print(repartir(20, "0"))

# 3. repartir(20, "5.5")
# Excepción: ValueError
# Devuelve: None
print(repartir(20, "5.5"))