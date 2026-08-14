"""
Ejercicio 3 - Modelo orientado a objetos
Semana 2: clase, objeto, __init__, self, __str__, encapsulamiento.
"""

ESTADOS_VALIDOS = ["Open", "In Progress", "Resolved", "Closed", "Cancelled"]


class Usuario:
    def __init__(self, id_usuario, nombre, email, rol):
        self.id_usuario = id_usuario
        self.nombre = nombre
        self.email = email
        self.rol = rol

    def __str__(self):
        return f"Usuario(#{self.id_usuario}, {self.nombre}, rol={self.rol})"


class Ticket:
    def __init__(self, id_ticket, titulo, categoria, prioridad, solicitante):
        self.id_ticket = id_ticket
        self.titulo = titulo
        self.categoria = categoria
        self.prioridad = prioridad
        self.solicitante = solicitante
        self.tecnico = None
        self._status = "Open"

    def cambiar_estado(self, nuevo_estado):
        if nuevo_estado not in ESTADOS_VALIDOS:
            print(f"Error: estado '{nuevo_estado}' no es valido. "
                  f"Use uno de {ESTADOS_VALIDOS}.")
            return False
        self._status = nuevo_estado
        return True

    def asignar_tecnico(self, tecnico):
        if tecnico.rol != "technician":
            print(f"Error: {tecnico.nombre} no tiene rol 'technician'.")
            return False
        self.tecnico = tecnico
        return True

    @property
    def status(self):
        return self._status

    def __str__(self):
        tecnico_str = self.tecnico.nombre if self.tecnico else "Sin asignar"
        return (f"Ticket(#{self.id_ticket}, {self.titulo}, "
                f"cat={self.categoria}, prio={self.prioridad}, "
                f"solicitante={self.solicitante.nombre}, tecnico={tecnico_str}, "
                f"estado={self._status})")


if __name__ == "__main__":
    usuario1 = Usuario(1, "Juan Perez", "juan@edu.gt", "requester")
    usuario2 = Usuario(2, "Ana Gomez", "ana@edu.gt", "technician")

    ticket1 = Ticket(1, "No enciende impresora", "Hardware", "High", usuario1)
    ticket2 = Ticket(2, "Error de login", "Software", "Medium", usuario1)
    ticket3 = Ticket(3, "Red lenta en laboratorio", "Network", "Critical", usuario1)

    tickets = [ticket1, ticket2, ticket3]
    usuarios = [usuario1, usuario2]

    print("--- Usuarios ---")
    for u in usuarios:
        print(u)

    print("\n--- Asignacion de tecnico ---")
    ticket1.asignar_tecnico(usuario2)
    print(ticket1)

    print("\n--- Intento de asignar tecnico invalido (usuario1 no es technician) ---")
    ticket2.asignar_tecnico(usuario1)

    print("\n--- Cambio de estado valido ---")
    ticket1.cambiar_estado("In Progress")
    print(ticket1)

    print("\n--- Intento de estado no permitido ---")
    ticket1.cambiar_estado("Pausado")

    print("\n--- Listado final de tickets ---")
    for t in tickets:
        print(t)
