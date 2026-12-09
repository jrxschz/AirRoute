class Nodo:
    def __init__(self, info, siguiente=None):
        self.info = info
        self.next = siguiente


class ListaEnlazada:
    def __init__(self):
        self.first = None
        self.size = 0

    def is_empty(self):
        return self.first is None

    def get_size(self):
        return self.size

    def add_first(self, x):
        self.first = Nodo(x, self.first)
        self.size += 1

    def remove_at(self, pos):
        if not 0 <= pos < self.size:
            return False
        if pos == 0:
            self.first = self.first.next
        else:
            anterior = self.first
            for _ in range(pos - 1):
                anterior = anterior.next
            anterior.next = anterior.next.next
        self.size -= 1
        return True

    def show(self):
        if self.is_empty():
            print("  El historial está vacío.")
        actual, posicion = self.first, 0
        while actual is not None:
            print(f"  [{posicion}] {actual.info}")
            actual, posicion = actual.next, posicion + 1
