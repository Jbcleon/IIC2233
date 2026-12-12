# IIC2233 — Programación Avanzada

Selección de mis tareas del curso **IIC2233 · Programación Avanzada**, desarrolladas en **Python**. El repositorio reúne tres trabajos sobre programación orientada a objetos, interfaces gráficas, comunicación cliente-servidor y procesamiento de datos.

## Tareas

| Entrega | Proyecto | Conceptos principales |
| --- | --- | --- |
| [T1](Tareas/T1) | **DCChexxploding** | Modelado de tableros y piezas, validación y búsqueda de soluciones. |
| [T2](Tareas/T2) | **DCConejoChico** | Juego gráfico con PyQt6, señales, animaciones, sockets y threads. |
| [T3](Tareas/T3) | **Consultas de cine y API de películas** | Generadores, `filter`, `map`, `reduce` y peticiones HTTP. |

Cada tarea conserva su README original con detalles de implementación y consideraciones de la entrega.

## Proyecto destacado: DCConejoChico

La [Tarea 2](Tareas/T2) implementa un juego de laberintos donde ConejoChico debe avanzar entre niveles evitando lobos y proyectiles, recogiendo y utilizando bombas, y administrando tiempo y vidas.

- Interfaz con ventanas de inicio y juego, inventario y pantalla final.
- Sprites animados y sonidos de victoria y derrota.
- Separación entre presentación y lógica del juego.
- Cliente y servidor comunicados mediante sockets, con threads para atender conexiones.
- Registro de puntajes y salón de la fama.

### Preparación

Usar **Python 3.10 o superior** y una sesión de escritorio para la interfaz gráfica. Desde la raíz:

```bash
git clone https://github.com/Jbcleon/IIC2233.git
cd IIC2233
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install PyQt6
```

En Windows, activar el entorno con `.venv\Scripts\activate`.

Los recursos están versionados en `Tareas/T2/assets/`, pero el cliente busca `assets/` dentro de su directorio de ejecución. Antes de iniciar, **copiar esa carpeta completa** a `Tareas/T2/entrega_final/cliente/assets/`.

### Iniciar servidor y cliente

Abrir dos terminales con el entorno virtual activado. Ejecutar primero el servidor:

```bash
cd Tareas/T2/entrega_final/servidor
python3 main.py 8000
```

En la segunda terminal, desde la raíz del repositorio:

```bash
cd Tareas/T2/entrega_final/cliente
python3 main.py 8000
```

Ambos procesos deben usar el mismo puerto disponible. Los archivos `parametros_servidor.json` y `parametros_cliente.json` están configurados con `localhost`. Mantener el directorio de ejecución indicado permite encontrar los JSON y recursos.

El nombre de usuario debe ser alfanumérico, tener entre 3 y 16 caracteres e incluir al menos una mayúscula y un número.

| Control | Acción |
| --- | --- |
| W, A, S, D | Mover a ConejoChico. |
| P | Pausar o reanudar. |
| G | Recoger un ítem. |
| Clics en inventario y laberinto | Seleccionar y usar ítems. |

Consultar el [README original de T2](Tareas/T2/README.md) para los detalles de las entregas intermedia y final.

## T1 y T3: recursos de apoyo

Estas entregas conservan el código desarrollado, pero **faltan algunos archivos provistos por el curso**:

- **T1:** `main.py` importa `imprimir_tablero` y utiliza una base `tableros.txt`; ambos deben recuperarse del material original para ejecutar el menú. Su formato de uso es `python3 main.py NOMBRE TABLERO`, dentro de `Tareas/T1/`.
- **T3:** `consultas.py` importa `utilidades` y `peli.py` importa `api`; esos módulos de apoyo no están incluidos. Las llamadas HTTP requieren además `requests` y el servidor del ejercicio.

Por ello, T1 y T3 se presentan como entregas académicas para lectura y revisión; no como aplicaciones autónomas listas para ejecutar.

## Estructura y alcance

```text
Tareas/
├── T1/
├── T2/
│   ├── assets/
│   ├── entrega_intermedia/
│   └── entrega_final/
│       ├── cliente/
│       └── servidor/
└── T3/
```

La rama principal conserva únicamente la carpeta de tareas, este README y `.gitignore`. Las actividades, ayudantías, experiencias y copias retiradas de esta vista permanecen en el historial de Git.

**Autor:** Julián Benjamín Contreras León.
