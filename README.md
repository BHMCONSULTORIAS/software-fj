# Software FJ - Sistema Integral de Gestión de Clientes, Servicios y Reservas

Curso: Programación (213023) - UNAD - Fase 4 (Manejo de excepciones en POO).
Aplicación en Python 3.12 **sin base de datos**: toda la información vive en objetos y listas;
solo se usa un archivo para el registro de eventos y errores (`logs/software_fj.log`).

## Ejecución
```bash
python main.py
```

## Estructura
| Archivo | Contenido |
|---|---|
| `excepciones.py` | Excepciones personalizadas (jerarquía desde `ErrorSoftwareFJ`) |
| `registro_logs.py` | Configuración del archivo de logs |
| `entidades.py` | Clase abstracta `EntidadBase` y clase `Cliente` (encapsulación y validaciones) |
| `servicios.py` | Clase abstracta `Servicio`, `ReservaSala`, `AlquilerEquipo`, `AsesoriaEspecializada` |
| `reserva.py` | Clase `Reserva` (confirmar, cancelar, procesar) |
| `main.py` | Simulación de 14 operaciones válidas e inválidas |

## Conceptos aplicados
- **Abstracción**: `EntidadBase` y `Servicio` (métodos abstractos).
- **Herencia y polimorfismo**: tres servicios sobrescriben `calcular_costo_base`, `validar_parametros` y `describir`.
- **Encapsulación**: atributos privados con `@property` y validación en los setters.
- **Sobrecarga**: `calcular_costo(horas)`, `calcular_costo(horas, impuesto)`, `calcular_costo(horas, impuesto, descuento)` y `calcular_costo_sin_impuesto`.
- **Excepciones**: personalizadas, `try/except/else/finally` y encadenamiento con `raise ... from ...`.
- **Logs**: cada error y evento relevante queda en `logs/software_fj.log`.

## Integrantes
- [NOMBRE INTEGRANTE 1]
- [NOMBRE INTEGRANTE 2]
- [NOMBRE INTEGRANTE 3]
- [NOMBRE INTEGRANTE 4]
- [NOMBRE INTEGRANTE 5]
