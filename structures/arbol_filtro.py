from structures.nodo import Nodo


class ArbolFiltro:
    def __init__(self):
        self.raiz = None

    def insertar(self, tecnico):
        nuevo = Nodo(tecnico)
        if self.raiz is None:
            self.raiz = nuevo
        else:
            self._insertar_rec(self.raiz, nuevo)

    def _insertar_rec(self, actual, nuevo):
        if nuevo.tecnico["puntuacion"] <= actual.tecnico["puntuacion"]:
            if actual.izquierda is None:
                actual.izquierda = nuevo
            else:
                self._insertar_rec(actual.izquierda, nuevo)
        else:
            if actual.derecha is None:
                actual.derecha = nuevo
            else:
                self._insertar_rec(actual.derecha, nuevo)

    def inorden(self, nodo, resultado):
        if nodo is not None:
            self.inorden(nodo.izquierda, resultado)
            resultado.append(nodo.tecnico)
            self.inorden(nodo.derecha, resultado)

    def obtener_todos(self):
        resultado = []
        self.inorden(self.raiz, resultado)
        return resultado[::-1]

    def limpiar(self):
        self.raiz = None