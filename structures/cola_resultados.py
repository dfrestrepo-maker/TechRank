from structures.nodo import Nodo


class ColaResultados:
    def __init__(self):
        self.frente = None
        self.tamanio = 0

    def encolar(self, tecnico):
        nuevo = Nodo(tecnico)
        if self.frente is None or tecnico["puntuacion"] > self.frente.tecnico["puntuacion"]:
            nuevo.siguiente = self.frente
            self.frente = nuevo
        else:
            actual = self.frente
            while actual.siguiente and actual.siguiente.tecnico["puntuacion"] >= tecnico["puntuacion"]:
                actual = actual.siguiente
            nuevo.siguiente = actual.siguiente
            actual.siguiente = nuevo
        self.tamanio += 1

    def desencolar(self):
        if self.frente is None:
            return None
        tecnico = self.frente.tecnico
        self.frente = self.frente.siguiente
        self.tamanio -= 1
        return tecnico

    def obtener_lista(self):
        lista = []
        actual = self.frente
        while actual:
            lista.append(actual.tecnico)
            actual = actual.siguiente
        return lista

    def limpiar(self):
        self.frente = None
        self.tamanio = 0

    def esta_vacia(self):
        return self.frente is None