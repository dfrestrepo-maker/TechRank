from structures.nodo import Nodo


class PilaHistorial:
    def __init__(self, capacidad=10):
        self.cima      = None
        self.tamanio   = 0
        self.capacidad = capacidad

    def apilar(self, busqueda):
        nuevo          = Nodo(busqueda)
        nuevo.siguiente = self.cima
        self.cima      = nuevo
        self.tamanio  += 1
        if self.tamanio > self.capacidad:
            self._eliminar_fondo()

    def desapilar(self):
        if self.esta_vacia():
            return None
        busqueda   = self.cima.tecnico
        self.cima  = self.cima.siguiente
        self.tamanio -= 1
        return busqueda

    def ver_cima(self):
        if self.esta_vacia():
            return None
        return self.cima.tecnico

    def obtener_lista(self):
        lista  = []
        actual = self.cima
        while actual:
            lista.append(actual.tecnico)
            actual = actual.siguiente
        return lista

    def esta_vacia(self):
        return self.cima is None

    def limpiar(self):
        self.cima    = None
        self.tamanio = 0

    def _eliminar_fondo(self):
        if self.cima is None:
            return
        if self.cima.siguiente is None:
            self.cima    = None
            self.tamanio = 0
            return
        actual = self.cima
        while actual.siguiente.siguiente:
            actual = actual.siguiente
        actual.siguiente = None
        self.tamanio -= 1