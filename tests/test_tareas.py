import unittest
from tareas import agregar, pendientes, filtrar_por_prioridad

class TestTareas(unittest.TestCase):
    def test_agregar(self):
        tareas = []
        self.assertEqual(agregar(tareas, "Leer")["id"], 1)
    def test_titulo_vacio(self):
        with self.assertRaises(ValueError):
            agregar([], "   ")

    # --- pruebas nuevas de prioridad ---
    def test_prioridad_por_defecto_media(self):
        self.assertEqual(agregar([], "Leer")["prioridad"], "media")

    def test_prioridad_valida_alta(self):
        self.assertEqual(agregar([], "Pagar luz", "alta")["prioridad"], "alta")

    def test_prioridad_invalida(self):
        with self.assertRaises(ValueError):
            agregar([], "Leer", "urgente")

    def test_filtrar_por_prioridad(self):
        tareas = []
        agregar(tareas, "Estudiar", "alta")
        agregar(tareas, "Lavar ropa", "baja")
        agregar(tareas, "Leer")
        altas = filtrar_por_prioridad(tareas, "alta")
        self.assertEqual([t["titulo"] for t in altas], ["Estudiar"])

    def test_filtrar_media_por_defecto(self):
        # Pedido en la revision cruzada del PR #1
        tareas = []
        agregar(tareas, "Leer")
        agregar(tareas, "Pagar luz", "alta")
        medias = filtrar_por_prioridad(tareas, "media")
        self.assertEqual([t["titulo"] for t in medias], ["Leer"])

    def test_filtrar_prioridad_invalida(self):
        with self.assertRaises(ValueError):
            filtrar_por_prioridad([], "urgente")

    def test_regresion_pendientes(self):
        tareas = []
        agregar(tareas, "Leer")
        agregar(tareas, "Correr", "baja")
        self.assertEqual(len(pendientes(tareas)), 2)
        self.assertEqual(pendientes(tareas)[1]["id"], 2)

if __name__ == "__main__":
    unittest.main()
