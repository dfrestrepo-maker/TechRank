from structures.nodo_doble import NodoDoble


class ListaDoble:
    def __init__(self):
        self.cabeza  = None
        self.cola    = None
        self.actual  = None
        self.tamanio = 0

    def agregar(self, tecnico):
        nuevo = NodoDoble(tecnico)
        if self.cabeza is None:
            self.cabeza = nuevo
            self.cola   = nuevo
            self.actual = nuevo
        else:
            nuevo.anterior = self.cola
            self.cola.siguiente = nuevo
            self.cola = nuevo
        self.tamanio += 1

    def cargar_desde_lista(self, lista):
        self.limpiar()
        for tecnico in lista:
            self.agregar(tecnico)

    def siguiente(self):
        if self.actual and self.actual.siguiente:
            self.actual = self.actual.siguiente
            return self.actual.tecnico
        return None

    def anterior(self):
        if self.actual and self.actual.anterior:
            self.actual = self.actual.anterior
            return self.actual.tecnico
        return None

    def ir_a_posicion(self, posicion):
        actual = self.cabeza
        for _ in range(posicion):
            if actual is None:
                return None
            actual = actual.siguiente
        if actual:
            self.actual = actual
            return self.actual.tecnico
        return None

    def tiene_siguiente(self):
        return self.actual is not None and self.actual.siguiente is not None

    def tiene_anterior(self):
        return self.actual is not None and self.actual.anterior is not None

    def posicion_actual(self):
        pos    = 0
        actual = self.cabeza
        while actual and actual is not self.actual:
            actual = actual.siguiente
            pos   += 1
        return pos

    def limpiar(self):
        self.cabeza  = None
        self.cola    = None
        self.actual  = None
        self.tamanio = 0

    def esta_vacia(self):
        return self.cabeza is None