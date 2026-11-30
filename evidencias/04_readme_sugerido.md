### README

#### Descripción del Proyecto

Este proyecto es un simple sistema de gestión de tareas con prioridades. Proporciona funciones para agregar tareas, obtener las tareas pendientes y filtrar tareas por prioridad. Además, incluye una validación de prioridades y pruebas para asegurar la funcionalidad.

#### Requisitos:

- Las tareas deben tener un título y una prioridad.
- Las prioridades válidas son "alta", "media" y "baja".
- La función `filtrar_por_prioridad` debe aceptar una lista de tareas y una prioridad, devolviendo las tareas que coinciden con la prioridad especificada.

#### Funciones:

1. **`agregar(tareas, titulo, prioridad="media")`**:
   - Agrega una nueva tarea a la lista de tareas.
   - El título debe estar en formato de cadena no vacío.
   - La prioridad debe ser una de las opciones válidas ("alta", "media" o "baja"). Si no es válida, se lanza un `ValueError`.
   - Retorna la tarea agregada.

2. **`pendientes(tareas)`**:
   - Retorna una lista con todas las tareas pendientes, manteniendo el orden de ingreso.

3. **`filtrar_por_prioridad(tareas, prioridad)`**:
   - Filtra y devuelve las tareas que tienen la prioridad especificada.
   - La prioridad debe ser una de las opciones válidas ("alta", "media" o "baja"). Si no es válida, se lanza un `ValueError`.

#### Pruebas:

1. **`test_agregar_valida`**:
   - Verifica que la función `agregar` agrega una tarea con la prioridad correcta y que el método `pendientes` devuelve la tarea correcta.

2. **`test_agregar_invalida_titulo`**:
   - Verifica que la función `agregar` lanza un `ValueError` cuando el título es nulo.

3. **`test_agregar_invalida_prioridad`**:
   - Verifica que la función `agregar` lanza un `ValueError` cuando la prioridad es inválida.

4. **`test_filtrar_por_prioridad`**:
   - Verifica que el método `filtrar_por_prioridad` devuelve las tareas con la prioridad correcta y que no devuelve tareas con prioridades incorrectas.

#### Ejecución de Pruebas

Para ejecutar las pruebas, es necesario tener instalado `pytest` en tu entorno virtual. Puedes instalar `pytest` con el siguiente comando:

```bash
pip install pytest
```

Luego, puedes ejecutar las pruebas con el siguiente comando en la consola:

```bash
python -m pytest
```

Este proyecto cumple con todos los requisitos especificados en el requisito MCP.