class TrayectoEncontrado:
    def __init__(self, lista_codigos, distancia, precio, duracion, escalas):
        self.lista_codigos = lista_codigos
        self.distancia = distancia
        self.precio = precio
        self.duracion = duracion
        self.escalas = escalas


class GrafoConPesos:
    def __init__(self):
        self.aeropuertos, self.adyacencia, self.adyacencia_inversa = {}, {}, {}

    def cargar_datos(self, lista_aeropuertos, lista_rutas):
        for aero in lista_aeropuertos:
            self.aeropuertos[aero.id], self.adyacencia[aero.id], self.adyacencia_inversa[aero.id] = aero, [], []
        for ruta in lista_rutas:
            if ruta.id_origen in self.adyacencia and ruta.id_destino in self.aeropuertos:
                self.adyacencia[ruta.id_origen].append(ruta)
                self.adyacencia_inversa[ruta.id_destino].append(ruta.id_origen)

    def buscar_id_por_iata(self, codigo_iata):
        codigo_iata = codigo_iata.strip().upper()
        return next((i for i, a in self.aeropuertos.items() if a.iata.upper() == codigo_iata), None)

    def _saltos_hasta_destino(self, id_destino, max_saltos):
        saltos, frontera, nivel = {id_destino: 0}, [id_destino], 0
        while frontera and nivel < max_saltos:
            nivel, siguiente = nivel + 1, []
            for nodo in frontera:
                for previo in self.adyacencia_inversa[nodo]:
                    if previo not in saltos:
                        saltos[previo] = nivel
                        siguiente.append(previo)
            frontera = siguiente
        return saltos

    def buscar_rutas(self, id_origen, id_destino, max_escalas, max_resultados=None):
        max_vuelos, resultados = max_escalas + 1, []
        saltos = self._saltos_hasta_destino(id_destino, max_vuelos)
        pila = [(id_origen, [self.aeropuertos[id_origen].iata], {id_origen}, 0.0, 0.0, 0.0)] if id_origen in saltos else []
        while pila and (max_resultados is None or len(resultados) < max_resultados):
            actual, camino, visitados, dist, precio, dur = pila.pop()
            if actual == id_destino:
                resultados.append(TrayectoEncontrado(camino, dist, precio, dur, len(camino) - 2))
                continue
            restantes = max_vuelos - len(camino)
            hijos, vistos = [], set()
            for ruta in self.adyacencia[actual]:
                sig = ruta.id_destino
                if sig not in visitados and sig not in vistos and saltos.get(sig, restantes + 1) <= restantes:
                    vistos.add(sig)
                    hijos.append((sig, camino + [self.aeropuertos[sig].iata], visitados | {sig},
                                  dist + ruta.distancia, precio + ruta.precio, dur + ruta.duracion))
            pila.extend(reversed(hijos))
        return resultados
