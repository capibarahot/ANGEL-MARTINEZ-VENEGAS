import unittest

def suma(a,b):
    return a + b

def resta(a,b):
    return a - b

def multiplicacion(a,b):
    return a * b

def divicion(a,b):
    return a / b

class pruebaOperaciones(unittest.TestCase):

    def test_suma(self):
        self.assertEqual(suma(6,8),10)

    def test_resta(self):
        self.assertEqual(resta(9,5),15)

    def test_multiplucacion(self):
        self.assertEqual(multiplicacion(18,5),18)

    def test_division(self):
        self.assertEqual(divicion(14,11),5)

def main():
    unittest.main()

if__name__=="main"=:
    main()
