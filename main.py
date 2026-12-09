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
==========================================
         AIRROUTE MANAGER - MENÚ          
==========================================
1. Buscar aeropuerto por ID (Interpolación)
2. Buscar rutas entre aeropuertos (Grafo + QuickSort)
3. Ver historial de búsquedas (Lista Enlazada)
4. Eliminar una búsqueda del historial (remove_at)
0. Salir"""

while True:
    print(MENU)
    opcion = input("Elige una opción: ").strip()

    if opcion == "1":
        id_texto = input("Introduce el ID numérico del aeropuerto (ej. 1229 para Madrid): ").strip()
        encontrado = busqueda_interpolacion(aeropuertos, int(id_texto)) if id_texto.isdecimal() else None
        if not id_texto.isdecimal():
            print("Error: El ID debe ser un número entero positivo.")
        elif encontrado is None:
            print("\n-> No existe ningún aeropuerto con ese ID en la base de datos.")
        else:
            print(f"\n-> Encontrado: [ID {encontrado.id}] {encontrado}")
            print(f"   Ciudad: {encontrado.ciudad} | Coordenadas: ({encontrado.lat}, {encontrado.lon})")
            historial.add_first(f"Consulta ID {encontrado.id}: {encontrado.iata} ({encontrado.nombre})")

    elif opcion == "2":
        origen_iata = input("Código IATA de origen (ej. MAD): ").strip().upper()
        destino_iata = input("Código IATA de destino (ej. JFK): ").strip().upper()
        id_origen, id_destino = grafo.buscar_id_por_iata(origen_iata), grafo.buscar_id_por_iata(destino_iata)
        if origen_iata == destino_iata or id_origen is None or id_destino is None:
            print("Error: El aeropuerto de origen y el de destino no pueden ser iguales." if origen_iata == destino_iata
                  else "Error: Uno o ambos códigos IATA no existen en el grafo.")
            continue

        escalas_txt = input("Máximo de escalas (cualquier número entero: 0 = directo, 1, 2, 3...) [por defecto: 1]: ").strip()
        if not escalas_txt.isdecimal():
            print("Aviso: Debes escribir un número entero (0, 1, 2, 3...). Se usará por defecto máximo 1 escala.")
        max_escalas, max_resultados = int(escalas_txt) if escalas_txt.isdecimal() else 1, None
        if max_escalas >= 3:
            print(f"Aviso: con {max_escalas} escalas el número de combinaciones puede ser enorme.")
            limite_txt = input("Número máximo de rutas a buscar [por defecto: 100000]: ").strip()
            max_resultados = int(limite_txt) if limite_txt.isdecimal() and int(limite_txt) > 0 else 100000
        criterio = input("Ordenar por (precio / duracion / distancia / escalas) [por defecto: precio]: ").strip().lower()
        criterio = criterio if criterio in ("precio", "duracion", "distancia", "escalas") else "precio"

        print(f"\nBuscando vuelos de {origen_iata} a {destino_iata} (máx. {max_escalas} escalas)...")
        trayectos = quicksort(grafo.buscar_rutas(id_origen, id_destino, max_escalas, max_resultados), criterio)
        if not trayectos:
            print("No se ha encontrado ninguna combinación de vuelos posible.")
            continue
        print(f"\nSe han encontrado {len(trayectos)} rutas. Mostrando las 5 mejores por {criterio}:")
        for i, t in enumerate(trayectos[:5], 1):
            print(f"  {i}. {' -> '.join(t.lista_codigos)} | Escalas: {t.escalas} | "
                  f"Precio: {t.precio:.2f} € | Duración: {t.duracion:.2f} h | Dist: {t.distancia:.0f} km")
        historial.add_first(f"Ruta {origen_iata}->{destino_iata} (máx {max_escalas} esc., orden: {criterio})")

    elif opcion == "3":
        print(f"\n--- HISTORIAL DE BÚSQUEDAS (Total: {historial.get_size()}) ---")
        historial.show()

    elif opcion == "4":
        historial.show()
        if not historial.is_empty():
            pos_txt = input("Introduce la posición [número] que quieres borrar: ").strip()
            print("Elemento eliminado correctamente de la lista enlazada." if pos_txt.isdecimal() and historial.remove_at(int(pos_txt))
                  else "Error: Posición fuera de rango.")

    elif opcion == "0":
        print("Saliendo de AirRoute Manager...")
        break
    else:
        print("Opción no válida. Inténtalo de nuevo.")
