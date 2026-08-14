"""
Ejercicio 2 - Menu modular de tickets en memoria
Semana 1: modularidad, listas de diccionarios, ciclos, condicionales.
"""

CATEGORIAS_VALIDAS = ["General", "Hardware", "Software", "Network"]
PRIORIDADES_VALIDAS = ["Low", "Medium", "High", "Critical"]

tickets = []
contador_ticket = 0


def pedir_opcion():
    print("\n=== Menu HelpDesk EDU ===")
    print("1. Registrar ticket")
    print("2. Listar tickets")
    print("3. Buscar por solicitante")
    print("4. Resumen por prioridad")
    print("5. Salir")
    return input("Seleccione una opcion: ").strip()


def registrar_ticket():
    global contador_ticket
    contador_ticket += 1

    solicitante = input("Solicitante: ").strip()
    while solicitante == "":
        solicitante = input("Solicitante (obligatorio): ").strip()

    titulo = input("Titulo: ").strip()
    while titulo == "":
        titulo = input("Titulo (obligatorio): ").strip()

    categoria = input(f"Categoria {CATEGORIAS_VALIDAS}: ").strip().capitalize()
    while categoria not in CATEGORIAS_VALIDAS:
        categoria = input("Categoria invalida, intente de nuevo: ").strip().capitalize()

    prioridad = input(f"Prioridad {PRIORIDADES_VALIDAS}: ").strip().capitalize()
    while prioridad not in PRIORIDADES_VALIDAS:
        prioridad = input("Prioridad invalida, intente de nuevo: ").strip().capitalize()

    ticket = {
        "numero": contador_ticket,
        "solicitante": solicitante,
        "titulo": titulo,
        "categoria": categoria,
        "prioridad": prioridad,
        "status": "Open",
    }
    tickets.append(ticket)
    print(f"Ticket #{ticket['numero']} registrado correctamente.")


def listar_tickets():
    if len(tickets) == 0:
        print("No hay tickets registrados todavia.")
        return
    print("\n--- Lista de tickets ---")
    for t in tickets:
        print(f"#{t['numero']} | {t['titulo']} | {t['categoria']} | "
              f"{t['prioridad']} | {t['status']} | {t['solicitante']}")


def buscar_por_solicitante():
    nombre = input("Nombre del solicitante a buscar: ").strip().lower()
    encontrados = [t for t in tickets if t["solicitante"].lower() == nombre]
    if len(encontrados) == 0:
        print("No se encontraron tickets para ese solicitante.")
        return
    print(f"\n--- Tickets de {nombre} ---")
    for t in encontrados:
        print(f"#{t['numero']} | {t['titulo']} | {t['prioridad']} | {t['status']}")


def mostrar_resumen():
    if len(tickets) == 0:
        print("No hay tickets para resumir.")
        return
    conteo = {}
    for t in tickets:
        p = t["prioridad"]
        conteo[p] = conteo.get(p, 0) + 1
    print("\n--- Resumen por prioridad ---")
    for prioridad in PRIORIDADES_VALIDAS:
        print(f"{prioridad}: {conteo.get(prioridad, 0)}")


def ejecutar_menu():
    while True:
        opcion = pedir_opcion()
        if opcion == "1":
            registrar_ticket()
        elif opcion == "2":
            listar_tickets()
        elif opcion == "3":
            buscar_por_solicitante()
        elif opcion == "4":
            mostrar_resumen()
        elif opcion == "5":
            print("Saliendo del sistema. Hasta luego.")
            break
        else:
            print("Opcion invalida, intente de nuevo.")


if __name__ == "__main__":
    ejecutar_menu()
