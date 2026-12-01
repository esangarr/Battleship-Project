# ⚓ Batalla Naval (Battleship CLI)

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?style=for-the-badge&logo=python&logoColor=white)
![Estado](https://img.shields.io/badge/Estado-Terminado-success?style=for-the-badge)
![Interfaz](https://img.shields.io/badge/Interfaz-Consola%20%2F%20CLI-black?style=for-the-badge)

Un juego clásico de **Batalla Naval** desarrollado íntegramente en Python para ejecutarse en terminal. Enfréntate a la computadora en un tablero de **10×10**, despliega tu flota con validaciones estratégicas en tiempo real y guarda un registro histórico de tus victorias y derrotas.

---

## ✨ Características Principales

* **Interfaz visual en consola:** Tablero dinámico de 10×10 renderizado con emojis para distinguir fácilmente agua, barcos, impactos y disparos fallidos.
* **Sistema de validación inteligente:** Evita errores al colocar barcos verificando límites del tablero (1–10), dirección (`h`/`v`), continuidad de casillas y colisiones entre embarcaciones.
* **Tablero de referencia independiente:** Registra tus disparos contra la flota enemiga sin revelar la posición de los barcos de la computadora.
* **Historial persistente (`history.txt`):** Guarda automáticamente el nombre del capitán, el resultado de la partida y los impactos logrados al finalizar cada juego.
* **Sin dependencias externas:** Construido 100% con Python estándar (únicamente requiere el módulo nativo `random`).

---

## 🛠️ Requisitos e Instalación

### Requisitos previos
* **Python 3.10 o superior** (necesario para el uso de estructuras `match/case` y soporte de emojis en terminal).
* Una terminal compatible con caracteres UTF-8 (Windows Terminal, PowerShell, VS Code Terminal, Bash, etc.).

### Ejecución
1. Clona este repositorio o descarga el archivo `main.py`:
   ```bash
   git clone [https://github.com/tu-usuario/batalla-naval-python.git](https://github.com/tu-usuario/batalla-naval-python.git)
   cd batalla-naval-python
   ```
2. Ejecuta el juego desde tu terminal:
   ```bash
   python main.py
   ```

---

## 📖 Manual de Usuario

### 1. Simbología del Tablero

| Símbolo | Significado | Descripción |
| :---: | :--- | :--- |
| 🌊 | **Agua** | Casilla vacía o zona aún no explorada. |
| ⛵ | **Barco** | Posición ocupada por una de tus embarcaciones. |
| 💥 | **Impacto** | Disparo certero que ha golpeado una parte de un barco. |
| 🚫 | **Fallo** | Disparo que cayó al agua sin golpear ningún objetivo. |

---

### 2. Tu Flota de Combate
Tanto tú como la computadora cuentan con **3 barcos** de distintos tamaños, sumando un total de **9 casillas objetivo**:

* **Barco 1 (Patrullera):** 2 casillas de longitud.
* **Barco 2 (Destructor):** 3 casillas de longitud.
* **Barco 3 (Acorazado):** 4 casillas de longitud.

> **Condición de victoria:** El primer jugador en acumular **9 impactos (`💥`)** sobre la flota enemiga gana la partida.

---

### 3. Guía Paso a Paso

#### Paso 1: Registro e Historial
Al iniciar el programa, ingresa tu **nombre de capitán**. Antes de comenzar la batalla, el sistema te preguntará si deseas consultar el archivo `history.txt` (`s`/`n`) para revisar los resultados de partidas anteriores.

#### Paso 2: Despliegue de Flota
Colocarás tus 3 barcos uno por uno siguiendo estas reglas:
1. **Elige la dirección:** Escribe `h` para colocar el barco en **horizontal** o `v` para **vertical**.
2. **Ingresa las coordenadas:** Escribe cada punto del barco en formato `x,y` (ejemplo: `3,4`), donde:
   * `x` es la **columna** (del `1` al `10`).
   * `y` es la **fila** (del `1` al `10`).
3. **Reglas de colocación:**
   * Todas las coordenadas deben estar dentro del rango `1` a `10`.
   * Las casillas deben ser **consecutivas** (sin espacios huecos) y seguir una **línea recta** acorde a la dirección elegida.
   * No puedes encimar un barco sobre otro ya colocado.

#### Paso 3: Fase de Combate (Turnos)
Una vez que la computadora genera su flota de forma aleatoria y sin colisiones, comienza el intercambio de disparos:
1. **Tu turno:** Ingresa las coordenadas `x,y` donde deseas atacar. El resultado se marcará en tu **tablero de referencia** (`💥` si acertaste o `🚫` si fallaste).
2. **Turno de la computadora:** Presiona `Enter` para continuar. La CPU realizará un disparo aleatorio sobre tu tablero y verás si logró impactar alguno de tus barcos.
3. El ciclo continúa hasta que uno de los dos hunda los 3 barcos del rival.

---

## ⚠️ Solución de Errores Comunes

| Mensaje en consola | Causa | Solución |
| :--- | :--- | :--- |
| `Formato inválido. Usa el formato x,y` | Se usó espacio en lugar de coma o faltó un número. | Escribe dos números separados por coma, ej. `5,8`. |
| `Las coordenadas deben estar entre 1 y 10` | Se ingresó un `0`, un número negativo o mayor a `10`. | Usa únicamente valores enteros del `1` al `10`. |
| `El barco no sigue una trayectoria recta` | Las coordenadas no coinciden con la dirección (`h` o `v`). | Si elegiste `h`, mantén la misma fila `y`; si elegiste `v`, mantén la misma columna `x`. |
| `El barco no es continuo` | Hay casillas saltadas entre los puntos ingresados. | Ingresa coordenadas contiguas una tras otra (ej. `2,1`, `2,2`, `2,3`). |
| `¡Error! Ese barco choca con otro` | Una casilla ya está ocupada por un barco previo. | Elige una ubicación libre en tu tablero. |

---

## 📁 Estructura del Repositorio

```text
📦 batalla-naval-python
 ┣ 📜 main.py        # Código fuente principal y lógica completa del juego
 ┣ 📜 history.txt    # Archivo generado automáticamente con el historial de partidas
 ┗ 📜 README.md      # Documentación y manual de usuario del proyecto
```

---

## 👨‍💻 Autor

Desarrollado por **Natalia Gutiérrez Bernal** y **Esteban Angeles Arriaga** como proyecto de programación en Python.