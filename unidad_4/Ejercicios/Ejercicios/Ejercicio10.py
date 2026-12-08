import inittest
"""Convertir grados celsius a Fahrenheit"""
def celsius_a_fahrenheit(celsius):
    return celsius * 9/ 5 + 32
class pruebaTemperatura(unittest.TestCase):
    def test_cero_grados(self):
        self.assertEqual(celcius_a_fahrenheit(0),32)
    def test_temperatura_desimal(self):
        self.assertAlmostEqual(celcius_a_fahrenheit(37.2),98.96)

