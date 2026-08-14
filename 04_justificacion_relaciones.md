# Justificación de relaciones - Modelo HelpDesk EDU

## User "1" -- "0..*" Ticket (solicitante)
Un usuario puede solicitar cero o muchos tickets a lo largo del tiempo, pero
cada ticket tiene exactamente un solicitante. Es **asociación**: ambos objetos
tienen ciclo de vida independiente. Si se elimina un ticket, el usuario sigue
existiendo, y viceversa.

## User "0..1" -- "0..*" Ticket (técnico)
Un ticket puede tener cero o un técnico asignado (todavía no asignado, o ya
asignado); un técnico puede atender cero o muchos tickets. También es
**asociación**, opcional del lado del técnico.

## Ticket "1" *-- "0..*" Comment
**Composición**: un comentario no tiene sentido ni existencia fuera de su
ticket. El rombo negro se coloca en `Ticket` porque es el "todo". Si el
ticket se elimina, sus comentarios se eliminan con él (ciclo de vida
dependiente).

## Ticket "1" *-- "0..*" History
**Composición** por la misma razón que `Comment`: el historial de eventos de
un ticket no existe de forma independiente; pertenece exclusivamente a ese
ticket.

## User "1" -- "0..*" Article
**Asociación**: un usuario (técnico) puede escribir cero o muchos artículos
de la base de conocimiento, pero un artículo publicado no desaparece si el
autor es eliminado del sistema (podría reasignarse o quedar huérfano); no hay
dependencia de ciclo de vida estricta como en la composición.

## Resumen de multiplicidades

| Relación | Tipo | Multiplicidad |
|---|---|---|
| User - Ticket (solicitante) | Asociación | 1 -- 0..* |
| User - Ticket (técnico) | Asociación | 0..1 -- 0..* |
| Ticket - Comment | Composición | 1 *-- 0..* |
| Ticket - History | Composición | 1 *-- 0..* |
| User - Article | Asociación | 1 -- 0..* |
