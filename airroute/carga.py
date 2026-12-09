import csv

from airroute.modelos import Aeropuerto, Ruta
from airroute.calculos import haversine, calcular_precio, calcular_tiempo


def cargar_aeropuertos(ruta_fichero):
    with open(ruta_fichero, encoding="utf-8") as archivo:
        return [Aeropuerto(*f[:5], f[6], f[7]) for f in csv.reader(archivo) if "\\N" not in (f[0], f[6], f[7])]


def cargar_rutas(ruta_fichero, aeropuertos):
    por_id = {a.id: a for a in aeropuertos}
    rutas = []
    with open(ruta_fichero, encoding="utf-8") as archivo:
        for fila in csv.reader(archivo):
            if "\\N" in (fila[3], fila[5]) or int(fila[3]) not in por_id or int(fila[5]) not in por_id:
                continue
            origen, destino = por_id[int(fila[3])], por_id[int(fila[5])]
            dist = haversine(origen.lat, origen.lon, destino.lat, destino.lon)
            rutas.append(Ruta(origen.id, destino.id, dist, calcular_precio(dist), calcular_tiempo(dist)))
    return rutas
