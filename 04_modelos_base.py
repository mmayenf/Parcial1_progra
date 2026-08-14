"""
Ejercicio 4 - Esqueletos Python consistentes con el diagrama UML
Semanas 3 y 4: relaciones entre clases, sin persistencia ni frameworks.
"""


class User:
    def __init__(self, id_usuario, nombre, email, rol):
        self.id_usuario = id_usuario
        self.nombre = nombre
        self.email = email
        self.rol = rol
        self.tickets_solicitados = []   # User "1" -- "0..*" Ticket (solicitante)
        self.tickets_asignados = []     # User "0..1" -- "0..*" Ticket (tecnico)
        self.articulos = []             # User "1" -- "0..*" Article

    def cambiar_rol(self, nuevo_rol):
        self.rol = nuevo_rol

    def __str__(self):
        return f"User(#{self.id_usuario}, {self.nombre}, rol={self.rol})"


class Ticket:
    def __init__(self, id_ticket, titulo, categoria, prioridad, solicitante):
        self.id_ticket = id_ticket
        self.titulo = titulo
        self.categoria = categoria
        self.prioridad = prioridad
        self.status = "Open"
        self.solicitante = solicitante         # asociacion con User
        self.tecnico = None                    # asociacion opcional con User
        self.comentarios = []                  # composicion: Ticket *-- Comment
        self.historial = []                    # composicion: Ticket *-- History
        solicitante.tickets_solicitados.append(self)

    def cambiar_estado(self, nuevo_estado):
        self.status = nuevo_estado
        self.historial.append(History(len(self.historial) + 1, f"Estado -> {nuevo_estado}", ""))

    def asignar_tecnico(self, tecnico):
        self.tecnico = tecnico
        tecnico.tickets_asignados.append(self)

    def agregar_comentario(self, comentario):
        # el comentario no existe sin su ticket: si el ticket se destruye,
        # sus comentarios se destruyen (composicion)
        self.comentarios.append(comentario)

    def __str__(self):
        return f"Ticket(#{self.id_ticket}, {self.titulo}, estado={self.status})"


class Comment:
    def __init__(self, id_comentario, texto, fecha):
        self.id_comentario = id_comentario
        self.texto = texto
        self.fecha = fecha

    def editar(self, texto_nuevo):
        self.texto = texto_nuevo

    def __str__(self):
        return f"Comment(#{self.id_comentario}, {self.texto})"


class History:
    def __init__(self, id_evento, evento, fecha):
        self.id_evento = id_evento
        self.evento = evento
        self.fecha = fecha

    def registrar(self, evento):
        self.evento = evento

    def __str__(self):
        return f"History(#{self.id_evento}, {self.evento})"


class Article:
    def __init__(self, id_articulo, titulo, contenido, autor):
        self.id_articulo = id_articulo
        self.titulo = titulo
        self.contenido = contenido
        self.autor = autor             # asociacion con User
        autor.articulos.append(self)

    def publicar(self):
        print(f"Articulo '{self.titulo}' publicado por {self.autor.nombre}.")

    def __str__(self):
        return f"Article(#{self.id_articulo}, {self.titulo})"


if __name__ == "__main__":
    solicitante = User(1, "Juan Perez", "juan@edu.gt", "requester")
    tecnico = User(2, "Ana Gomez", "ana@edu.gt", "technician")

    ticket = Ticket(1, "No enciende impresora", "Hardware", "High", solicitante)
    ticket.asignar_tecnico(tecnico)
    ticket.agregar_comentario(Comment(1, "Revisando cable de poder", "2026-08-13"))
    ticket.cambiar_estado("In Progress")

    articulo = Article(1, "Como reiniciar la impresora", "Pasos basicos...", tecnico)
    articulo.publicar()

    print(ticket)
    print(f"Comentarios: {[str(c) for c in ticket.comentarios]}")
    print(f"Historial: {[str(h) for h in ticket.historial]}")
    print(f"Articulos de {tecnico.nombre}: {[str(a) for a in tecnico.articulos]}")
