"""Guion del clip de prueba. Cada frase: (id, texto en pantalla, texto fonético o None, pausa posterior en s)."""

FRASES = [
    ("gancho1", "En 1925, un hombre vendió la Torre Eiffel.", "En mil novecientos veinticinco, un hombre vendió la torre Eifel.", 0.35),
    ("gancho2", "Había un problema: no era suya.", None, 0.55),
    ("conde", "Se hacía llamar conde Victor Lustig.", "Se hacía llamar conde Víctor Lústig.", 0.25),
    ("noconde", "Pero no era conde. Era estafador.", None, 0.5),
    ("diario", "Un día leyó que la torre se oxidaba y que mantenerla costaba una fortuna.", None, 0.4),
    ("papel", "Así que falsificó papel oficial, se inventó un cargo…", "Así que falsificó papel oficial, se inventó un cargo,", 0.15),
    ("cita", "…y citó en secreto a los chatarreros de París.", "y citó en secreto a los chatarreros de París.", 0.45),
    ("oferta", "«Vamos a desmontarla. Siete mil toneladas de hierro, para el mejor postor.»", "Vamos a desmontarla. Siete mil toneladas de hierro, para el mejor postor.", 0.3),
    ("silencio", "«Y ni una palabra a nadie.»", "Y ni una palabra a nadie.", 0.5),
    ("pica", "Uno picó: André Poisson.", "Uno picó: André Puasón.", 1.0),
    ("soborno", "Pagó por la torre… y encima añadió un soborno.", "Pagó por la torre, y encima, añadió un soborno.", 0.5),
    ("viena", "Lustig huyó a Viena y esperó el escándalo en los periódicos.", "Lústig huyó a Viena, y esperó el escándalo en los periódicos.", 0.3),
    ("nada", "Nunca llegó. A Poisson le daba demasiada vergüenza ir a la policía.", "Nunca llegó. A Puasón le daba demasiada vergüenza ir a la policía.", 0.5),
    ("vuelta", "¿Y qué hizo Lustig entonces?", "¿Y qué hizo Lústig entonces?", 0.45),
    ("otravez", "Volver a París… e intentar venderla otra vez.", "Volver a París, e intentar venderla otra vez.", 1.6),
]
