import math

RADIO_TIERRA_KM, TARIFA_BASE_EUR, PRECIO_POR_KM = 6371, 30, 0.10
VELOCIDAD_MEDIA, TIEMPO_EXTRA = 800, 0.5


def haversine(lat1, lon1, lat2, lon2):
    lat1, lon1, lat2, lon2 = map(math.radians, (lat1, lon1, lat2, lon2))
    a = math.sin((lat2 - lat1) / 2) ** 2 + math.cos(lat1) * math.cos(lat2) * math.sin((lon2 - lon1) / 2) ** 2
    return RADIO_TIERRA_KM * 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))


def calcular_precio(distancia):
    return TARIFA_BASE_EUR + PRECIO_POR_KM * distancia


def calcular_tiempo(distancia):
    return distancia / VELOCIDAD_MEDIA + TIEMPO_EXTRA
