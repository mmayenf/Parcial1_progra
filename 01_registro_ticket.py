"""
Ejercicio 1 - Registro de un ticket por consola
Semana 1: entrada/salida, conversion, condicionales, listas, diccionarios.
"""

CATEGORIAS_VALIDAS = ["General", "Hardware", "Software", "Network"]
PRIORIDADES_VALIDAS = ["Low", "Medium", "High", "Critical"]


def pedir_numero_ticket():
    while True:
        entrada = input("Numero de ticket: ").strip()
        try:
            numero = int(entrada)
            return numero
        except ValueError:
            print("Error: el numero de ticket debe ser un entero. Intente de nuevo.")


def pedir_texto_obligatorio(etiqueta):
    while True:
        valor = input(f"{etiqueta}: ").strip()
        if valor == "":
            print(f"Error: {etiqueta} no puede estar vacio.")
            continue
        return valor


def pedir_categoria():
    while True:
        valor = input(f"Categoria {CATEGORIAS_VALIDAS}: ").strip().capitalize()
        if valor in CATEGORIAS_VALIDAS:
            return valor
        print(f"Error: categoria invalida. Use una de {CATEGORIAS_VALIDAS}.")


def pedir_prioridad():
    while True:
        valor = input(f"Prioridad {PRIORIDADES_VALIDAS}: ").strip().capitalize()
        if valor in PRIORIDADES_VALIDAS:
            return valor
        print(f"Error: prioridad invalida. Use una de {PRIORIDADES_VALIDAS}.")


def registrar_ticket():
    numero = pedir_numero_ticket()
    solicitante = pedir_texto_obligatorio("Solicitante")
    titulo = pedir_texto_obligatorio("Titulo")
    descripcion = pedir_texto_obligatorio("Descripcion")
    categoria = pedir_categoria()
    prioridad = pedir_prioridad()

    ticket = {
        "numero": numero,
        "solicitante": solicitante,
        "titulo": titulo,
        "descripcion": descripcion,
        "categoria": categoria,
        "prioridad": prioridad,
        "status": "Open",
    }
    return ticket


def mostrar_resumen(ticket):
    print("\n--- Resumen del ticket ---")
    print(f"#{ticket['numero']} | {ticket['titulo']} | {ticket['categoria']} | "
          f"Prioridad: {ticket['prioridad']} | Estado: {ticket['status']} | "
          f"Solicitante: {ticket['solicitante']}")
    print(f"Descripcion: {ticket['descripcion']}\n")


if __name__ == "__main__":
    print("=== Registro de ticket (HelpDesk EDU) ===")
    ticket = registrar_ticket()
    mostrar_resumen(ticket)
