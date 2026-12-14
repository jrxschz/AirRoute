from pathlib import Path
from airroute.carga import cargar_aeropuertos, cargar_rutas
from airroute.algoritmos import quicksort, busqueda_interpolacion
from airroute.grafo import GrafoConPesos
from airroute.historial import ListaEnlazada

DATA = Path(__file__).parent / "Data"
aeropuertos = quicksort(cargar_aeropuertos(DATA / "airports.dat"), "id")
grafo = GrafoConPesos()
grafo.cargar_datos(aeropuertos, cargar_rutas(DATA / "routes.dat", aeropuertos))
historial = ListaEnlazada()
MENU = """
AirRoute Manager
1. Buscar aeropuerto por ID
2. Buscar rutas entre aeropuertos
3. Ver historial de búsquedas
4. Borrar una búsqueda del historial
0. Salir"""

while True:
    print(MENU)
    opcion = input("Elige una opción: ").strip()

    if opcion == "1":
        id_texto = input("ID del aeropuerto: ").strip()
        encontrado = busqueda_interpolacion(aeropuertos, int(id_texto)) if id_texto.isdecimal() else None
        if not id_texto.isdecimal():
            print("El ID tiene que ser un número.")
        elif encontrado is None:
            print("No hay ningún aeropuerto con ese ID.")
        else:
            print(f"{encontrado.id}: {encontrado}")
            print(f"Ciudad: {encontrado.ciudad}, coordenadas: ({encontrado.lat}, {encontrado.lon})")
            historial.add_first(f"ID {encontrado.id}: {encontrado.iata} ({encontrado.nombre})")

    elif opcion == "2":
        origen_iata = input("Origen (IATA): ").strip().upper()
        destino_iata = input("Destino (IATA): ").strip().upper()
        id_origen, id_destino = grafo.buscar_id_por_iata(origen_iata), grafo.buscar_id_por_iata(destino_iata)
        if origen_iata == destino_iata or id_origen is None or id_destino is None:
            print("El origen y el destino no pueden ser el mismo." if origen_iata == destino_iata
                  else "Algún código IATA no existe.")
            continue

        escalas_txt = input("Máximo de escalas: ").strip()
        if escalas_txt and not escalas_txt.isdecimal():
            print("No es un número, se usa 1 escala.")
        max_escalas, max_resultados = int(escalas_txt) if escalas_txt.isdecimal() else 1, None
        if max_escalas >= 3:
            print(f"Con {max_escalas} escalas puede haber muchísimas rutas.")
            limite_txt = input("Máximo de rutas a buscar: ").strip()
            max_resultados = int(limite_txt) if limite_txt.isdecimal() and int(limite_txt) > 0 else 100000
        criterio = input("Ordenar por precio, duracion, distancia o escalas : ").strip().lower()
        criterio = criterio if criterio in ("precio", "duracion", "distancia", "escalas") else "precio"

        print(f"Buscando vuelos de {origen_iata} a {destino_iata}...")
        trayectos = quicksort(grafo.buscar_rutas(id_origen, id_destino, max_escalas, max_resultados), criterio)
        if not trayectos:
            print("No se han encontrado rutas.")
            continue
        print(f"{len(trayectos)} rutas encontradas. Las 5 mejores por {criterio}:")
        for i, t in enumerate(trayectos[:5], 1):
            print(f"{i}. {'-'.join(t.lista_codigos)}  escalas: {t.escalas}, "
                  f"precio: {t.precio:.2f} €, duración: {t.duracion:.2f} h, distancia: {t.distancia:.0f} km")
        historial.add_first(f"Ruta {origen_iata}-{destino_iata}, {max_escalas} escalas, por {criterio}")

    elif opcion == "3":
        print(f"Historial ({historial.get_size()}):")
        historial.show()

    elif opcion == "4":
        historial.show()
        if not historial.is_empty():
            pos_txt = input("Posición a borrar: ").strip()
            print("Borrado." if pos_txt.isdecimal() and historial.remove_at(int(pos_txt))
                  else "Esa posición no existe.")

    elif opcion == "0":
        print("Adiós.")
        break
    else:
        print("Opción no válida.")
