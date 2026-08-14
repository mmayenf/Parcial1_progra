# Serie III - Práctica en Visual Studio Code (HelpDesk EDU)

Preparación previa al Primer Parcial - Programación II.
Todos los programas se ejecutan con `python nombre_archivo.py` desde la terminal integrada de Visual Studio Code, usando Python 3 estándar y almacenamiento en memoria (sin librerías externas ni base de datos).

> Nota: las capturas de este README se generaron ejecutando cada script en
> terminal. Sustitúyelas por tus propias capturas de pantalla de VS Code
> (`Ctrl+Shift+M` o el botón de Run) antes de entregar, tal como pide el
> enunciado.

---

## Ejercicio 1. Registro de un ticket por consola (Semana 1)

**Archivo:** `01_registro_ticket.py`

Solicita número de ticket, solicitante, título, descripción, categoría y
prioridad. Valida el número con `try/except ValueError`, rechaza campos
vacíos, valida categoría/prioridad contra listas permitidas y guarda el
registro en un diccionario con `status = "Open"`.

**Prueba realizada:** número inválido (`abc`) seguido de un número válido
(`123`) y registro completo.

```
$ python 01_registro_ticket.py
```
Ver salida completa en [`evidencias/ejercicio1.txt`](evidencias/ejercicio1.txt).

---

## Ejercicio 2. Menú modular de tickets en memoria (Semana 1)

**Archivo:** `02_menu_helpdesk.py`

Refactoriza el ejercicio 1 como programa modular: `pedir_opcion()`,
`registrar_ticket()`, `listar_tickets()`, `buscar_por_solicitante()`,
`mostrar_resumen()` y `ejecutar_menu()`. Usa una lista de diccionarios,
`append()`, `while`, `if/elif/else`, `for` y comparación sin distinguir
mayúsculas/minúsculas. Incluye `if __name__ == "__main__":`.

**Prueba realizada:** 3 tickets registrados, búsqueda por solicitante
(`Juan Perez`, con 2 resultados) y resumen por prioridad antes de salir.

```
$ python 02_menu_helpdesk.py
```
Ver salida completa en [`evidencias/ejercicio2.txt`](evidencias/ejercicio2.txt).

---

## Ejercicio 3. Modelo orientado a objetos (Semana 2)

**Archivo:** `03_modelos.py`

Clases `Usuario` (id, nombre, email, rol) y `Ticket` (id, título, categoría,
prioridad, solicitante, técnico opcional, estado). Usa `__init__`, `self` y
`__str__` en ambas clases. El estado se encapsula como `_status` y se
modifica solo mediante `cambiar_estado()`. `asignar_tecnico()` valida que el
rol sea `technician`.

**Prueba realizada:** asignación de técnico válida, intento de asignar un
usuario sin rol `technician` (rechazado), cambio de estado a `In Progress` y
un intento de estado no permitido (`Pausado`, rechazado).

```
$ python 03_modelos.py
```
Ver salida completa en [`evidencias/ejercicio3.txt`](evidencias/ejercicio3.txt).

---

## Ejercicio 4. UML y relaciones del dominio HelpDesk EDU (Semanas 3 y 4)

**Archivos:** `04_modelo_helpdesk.puml`, `04_modelos_base.py`,
`04_justificacion_relaciones.md`

Modela `User`, `Ticket`, `Comment`, `History` y `Article`. Representa
`User "1" -- "0..*" Ticket` (solicitante), `User "0..1" -- "0..*" Ticket`
(técnico), `Ticket "1" *-- "0..*" Comment`, `Ticket "1" *-- "0..*" History`
(composiciones, rombo negro en `Ticket`) y `User "1" -- "0..*" Article`
(asociación). Los esqueletos Python son consistentes con el diagrama; la
justificación de cada relación está en `04_justificacion_relaciones.md`.

**Prueba realizada:** creación de solicitante, técnico, ticket, comentario y
artículo; se imprime el objeto `Ticket` con sus comentarios, historial y los
artículos del técnico.

```
$ python 04_modelos_base.py
```
Ver salida completa en [`evidencias/ejercicio4.txt`](evidencias/ejercicio4.txt).
Diagrama renderizado con la extensión PlantUML en VS Code a partir de
`04_modelo_helpdesk.puml`.

---

## Ejercicio 5. Miniaplicación HelpDesk organizada por módulos (Semana 5)

**Carpeta:** `05_helpdesk_app/` (`modelos.py`, `servicios.py`, `main.py`)

- `modelos.py`: clases `Usuario` y `Ticket` (sin menú).
- `servicios.py`: `registrar_ticket()`, `listar_tickets()`,
  `buscar_ticket()`, `asignar_tecnico()`, `cambiar_estado()`.
- `main.py`: menú principal, importa `modelos` y `servicios`, usa
  `if __name__ == "__main__":`.

**Cómo ejecutar:**
```
cd 05_helpdesk_app
python main.py
```

**Prueba realizada:** flujo completo — crear solicitante y técnico,
registrar ticket, asignarlo, cambiar su estado a `In Progress` y listarlo —
ejecutado desde `05_helpdesk_app` sin errores de importación.

Ver salida completa en [`evidencias/ejercicio5.txt`](evidencias/ejercicio5.txt).
