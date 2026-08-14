"""
Ejercicio 5 - servicios.py
Operaciones sobre la lista de tickets en memoria.
"""

from modelos import Ticket


def registrar_ticket(tickets, id_ticket, titulo, categoria, prioridad, solicitante):
    ticket = Ticket(id_ticket, titulo, categoria, prioridad, solicitante)
    tickets.append(ticket)
    return ticket


def listar_tickets(tickets):
    if len(tickets) == 0:
        print("No hay tickets registrados.")
        return
    for t in tickets:
        print(t)


def buscar_ticket(tickets, id_ticket):
    for t in tickets:
        if t.id_ticket == id_ticket:
            return t
    return None


def asignar_tecnico(tickets, id_ticket, tecnico):
    ticket = buscar_ticket(tickets, id_ticket)
    if ticket is None:
        print(f"No existe el ticket #{id_ticket}.")
        return False
    if not ticket.asignar_tecnico(tecnico):
        print(f"{tecnico.nombre} no tiene rol 'technician', no se puede asignar.")
        return False
    return True


def cambiar_estado(tickets, id_ticket, nuevo_estado):
    ticket = buscar_ticket(tickets, id_ticket)
    if ticket is None:
        print(f"No existe el ticket #{id_ticket}.")
        return False
    if not ticket.cambiar_estado(nuevo_estado):
        print(f"Estado '{nuevo_estado}' invalido.")
        return False
    return True
