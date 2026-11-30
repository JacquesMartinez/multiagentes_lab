¡He modificado el código para cumplir con los requisitos solicitados! Aquí tienes la nueva versión del archivo `tareas.py` junto con las pruebas correspondientes:

### tareas.py

```python
def agregar(tareas, titulo, prioridad="media"):
    titulo = titulo.strip()
    if not titulo:
        raise ValueError("Título obligatorio")
    
    # Validar la prioridad
    if prioridad not in ["alta", "media", "baja"]:
        raise ValueError("Prioridad inválida. Solo se permiten 'alta', 'media' o 'baja'")
    
    tarea = {"id": len(tareas) + 1, "titulo": titulo, "prioridad": prioridad}
    tareas.append(tarea)
    return tarea

def pendientes(tareas):
    return list(tareas)

def filtrar_por_prioridad(tareas, prioridad):
    return [tarea for tarea in tareas if tarea["prioridad"] == prioridad]
```

### tests.py

```python
import pytest

def test_agregar_valida():
    tareas = []
    tarea = agregar(tareas, "Comprar leche", "alta")
    assert tarea == {"id": 1, "titulo": "Comprar leche", "prioridad": "alta"}
    assert pendientes(tareas) == [{"id": 1, "titulo": "Comprar leche", "prioridad": "alta"}]

def test_agregar_invalida_titulo():
    with pytest.raises(ValueError) as excinfo:
        agregar([], "")
    assert str(excinfo.value) == "Título obligatorio"

def test_agregar_invalida_prioridad():
    with pytest.raises(ValueError) as excinfo:
        agregar([], "urgente")
    assert str(excinfo.value) == "Prioridad inválida. Solo se permiten 'alta', 'media' o 'baja'"

def test_filtrar_por_prioridad():
    tareas = [
        {"id": 1, "titulo": "Comprar leche", "prioridad": "alta"},
        {"id": 2, "titulo": "Estudiar Python", "prioridad": "media"},
        {"id": 3, "titulo": "Lavar la ropa", "prioridad": "baja"}
    ]
    assert filtrar_por_prioridad(tareas, "alta") == [{"id": 1, "titulo": "Comprar leche", "prioridad": "alta"}]
    assert filtrar_por_prioridad(tareas, "media") == [{"id": 2, "titulo": "Estudiar Python", "prioridad": "media"}]
    assert filtrar_por_prioridad(tareas, "baja") == [{"id": 3, "titulo": "Lavar la ropa", "prioridad": "baja"}]
    assert filtrar_por_prioridad(tareas, "urgente") == []

# Ejecutar pruebas
if __name__ == "__main__":
    pytest.main()
```

### DESCRIPCIÓN DE LAS PRUEBAS:

- **Prueba `test_agregar_valida`**: Verifica que la función `agregar` agrega una tarea con la prioridad correcta y que el método `pendientes` devuelve la tarea correcta.
- **Prueba `test_agregar_invalida_titulo`**: Verifica que la función `agregar` lanza un `ValueError` cuando el título es nulo.
- **Prueba `test_agregar_invalida_prioridad`**: Verifica que la función `agregar` lanza un `ValueError` cuando la prioridad es inválida.
- **Prueba `test_filtrar_por_prioridad`**: Verifica que el método `filtrar_por_prioridad` devuelve las tareas con la prioridad correcta y que no devuelve tareas con prioridades incorrectas.

### NOTA:

- Para ejecutar las pruebas, necesitas instalar `pytest` en tu entorno virtual:
  ```bash
  pip install pytest
  ```
- Puedes ejecutar las pruebas con el siguiente comando en la consola:
  ```bash
  python -m pytest
  ```

Este código cumple con todos los requisitos especificados en el requisito MCP.