from logic.filtrador import filtrar


def obtener_ranking(empleo_id, genero=None, disponible=None, precio_max=None, puntuacion_min=None):
    cola = filtrar(
        empleo_id=empleo_id,
        genero=genero,
        disponible=disponible,
        precio_max=precio_max,
        puntuacion_min=puntuacion_min
    )
    return cola.obtener_lista()