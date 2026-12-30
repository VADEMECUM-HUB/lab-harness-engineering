"""Pruebas unitarias rápidas del arnés C·17."""
import unittest
from tax_helper import calcular_total


class TestTaxHelper(unittest.TestCase):
    def test_peninsula_iva_21(self):
        res = calcular_total(100.0, "ES-PEN")
        self.assertEqual(res["tax_name"], "IVA")
        self.assertEqual(res["tax_eur"], 21.0)
        self.assertEqual(res["total_eur"], 121.0)

    def test_baleares_iva_21(self):
        res = calcular_total(200.0, "ES-BAL")
        self.assertEqual(res["total_eur"], 242.0)

    def test_canarias_igic_7(self):
        res = calcular_total(100.0, "ES-CN")
        self.assertEqual(res["tax_name"], "IGIC")
        self.assertEqual(res["tax_eur"], 7.0)
        self.assertEqual(res["total_eur"], 107.0)

    def test_redondeo_dos_decimales(self):
        res = calcular_total(49.99, "ES-CN")
        self.assertEqual(res["tax_eur"], 3.5)
        self.assertEqual(res["total_eur"], 53.49)

    def test_base_negativa_rechazada(self):
        with self.assertRaises(ValueError):
            calcular_total(-10.0, "ES-PEN")

    def test_region_invalida_rechazada(self):
        with self.assertRaises(ValueError):
            calcular_total(50.0, "XX-99")


if __name__ == "__main__":
    unittest.main()
