from structures.arbol_filtro import ArbolFiltro
from structures.cola_resultados import ColaResultados
from data.tecnicos import TECNICOS


def construir_arbol(empleo_id):
    arbol = ArbolFiltro()
    for tecnico in TECNICOS:
        if tecnico["empleo_id"] == empleo_id:
            arbol.insertar(tecnico)
    return arbol


def filtrar(empleo_id, genero=None, disponible=None, precio_max=None, puntuacion_min=None):
    arbol = construir_arbol(empleo_id)
    todos = arbol.obtener_todos()

    cola = ColaResultados()
    for tecnico in todos:
        if genero and tecnico["genero"] != genero:
            continue
        if disponible is not None and tecnico["disponible"] != disponible:
            continue
        if precio_max is not None and tecnico["precio"] > precio_max:
            continue
        if puntuacion_min is not None and tecnico["puntuacion"] < puntuacion_min:
            continue
        cola.encolar(tecnico)

    return cola