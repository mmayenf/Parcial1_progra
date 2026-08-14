"""
Ejercicio 5 - modelos.py
Clases Usuario y Ticket (sin menu).
"""

ESTADOS_VALIDOS = ["Open", "In Progress", "Resolved", "Closed", "Cancelled"]


class Usuario:
    def __init__(self, id_usuario, nombre, rol):
        self.id_usuario = id_usuario
        self.nombre = nombre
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

    @property
    def status(self):
        return self._status

    def cambiar_estado(self, nuevo_estado):
        if nuevo_estado not in ESTADOS_VALIDOS:
            return False
        self._status = nuevo_estado
        return True

    def asignar_tecnico(self, tecnico):
        if tecnico.rol != "technician":
            return False
        self.tecnico = tecnico
        return True

    def __str__(self):
        tecnico_str = self.tecnico.nombre if self.tecnico else "Sin asignar"
        return (f"Ticket(#{self.id_ticket}, {self.titulo}, {self.categoria}, "
                f"{self.prioridad}, tecnico={tecnico_str}, estado={self._status})")
