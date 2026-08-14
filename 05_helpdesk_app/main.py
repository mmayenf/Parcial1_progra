"""
Ejercicio 5 - main.py
Menu principal: importa modelos y servicios, flujo minimo de HelpDesk EDU.
"""

from modelos import Usuario
import servicios

tickets = []


def flujo_demo():
    """Flujo minimo: crear solicitante y tecnico, registrar ticket,
    asignarlo, cambiar su estado y listarlo."""
    solicitante = Usuario(1, "Juan Perez", "requester")
    tecnico = Usuario(2, "Ana Gomez", "technician")

    ticket = servicios.registrar_ticket(
        tickets, 1, "No enciende impresora", "Hardware", "High", solicitante
    )
    print(f"Ticket creado: {ticket}")

    servicios.asignar_tecnico(tickets, ticket.id_ticket, tecnico)
    print(f"Despues de asignar tecnico: {ticket}")

    servicios.cambiar_estado(tickets, ticket.id_ticket, "In Progress")
    print(f"Despues de cambiar estado: {ticket}")

    print("\n--- Listado de tickets ---")
    servicios.listar_tickets(tickets)


def ejecutar_menu():
    while True:
        print("\n=== HelpDesk EDU ===")
        print("1. Ejecutar flujo de demostracion")
        print("2. Listar tickets")
        print("3. Salir")
        opcion = input("Seleccione una opcion: ").strip()

        if opcion == "1":
            flujo_demo()
        elif opcion == "2":
            servicios.listar_tickets(tickets)
        elif opcion == "3":
            print("Saliendo...")
            break
        else:
            print("Opcion invalida.")


if __name__ == "__main__":
    ejecutar_menu()
