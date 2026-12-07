El proyecto esta bastante bien resuelto, me ha sorprendido mucho el uso de TypedDict, muy bien!! Aun asi, hay una serie de problemas que hacen que no siga el subject.

- Las fechas deberian ser de tipo datetime, sin fallback a str.
- Los campos opcionales deberian ser Optional[str] con default=None.
- Evitar en general el uso comodin de de "Any".
- En ex1, signal_strength es >= 7 pero subject pide > 7.
- Los enums pueden declararse como ContactType.X en lugar de strings.
- Es mas robusto eliminar los inicios de los mensajes de error con .removeprefix() en lugar de [13:].
- Los nombres de las clases deberian seguir el subject (ej: Rank en vez de CrewMemberRank, CrewMember en lugar de CrewMemberValidation, etc).
- En ex2, a budget_millions le falta un 0 (10000.0 million dollars segun subject).

Por lo demas todo bien! hjasddjkhsa


TypedDict muy bien


datetime, no str todos!!
datetime.fromisoformat("2026-11-08T09:40:33"),
datetime(2026, 11, 30, 9, 30, 45),

campos opcionales con Optional[str] y default=None >> ex0, ex1



aprovecha indentacion data: list[StationData]

ex1:

signal_strength >= 7 es >
evitar Any y poner valores como ContactType.X

msg[13:] -> msg.removeprefix(...)

ex2:

quiza evitar Any
CrewMemberRank | str -> solo CrewMemberRank o mejor llamarlo Rank segun subject

CrewMemberValidation -> llamarlo CrewMember
Validation nombres clases no hace falta

budget_millions 1000000000 falta un 0 (10000.0 million dollars)
evitar Any
