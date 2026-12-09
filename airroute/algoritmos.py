def quicksort(lista, criterio):
    if len(lista) <= 1:
        return lista
    pivote = getattr(lista[len(lista) // 2], criterio)
    menores = [x for x in lista if getattr(x, criterio) < pivote]
    iguales = [x for x in lista if getattr(x, criterio) == pivote]
    mayores = [x for x in lista if getattr(x, criterio) > pivote]
    return quicksort(menores, criterio) + iguales + quicksort(mayores, criterio)


def busqueda_interpolacion(a, x):
    low, high = 0, len(a) - 1
    while low <= high and a[low].id <= x <= a[high].id:
        if a[high].id == a[low].id:
            return a[low] if a[low].id == x else None
        pos = low + int((x - a[low].id) / (a[high].id - a[low].id) * (high - low))
        if a[pos].id == x:
            return a[pos]
        if a[pos].id < x:
            low = pos + 1
        else:
            high = pos - 1
    return None
