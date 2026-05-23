import requests

# API KEY de GraphHopper
API_KEY = "7d96c1ac-81ee-42ec-b670-c4b31f831edd"

while True:

    # Solicitar ciudades
    origen = input("Ciudad de Origen: ")

    # Salir con q
    if origen.lower() == "q":
        print("Programa finalizado.")
        break

    destino = input("Ciudad de Destino: ")

    if destino.lower() == "q":
        print("Programa finalizado.")
        break

    # URL de geocoding para obtener coordenadas
    url_origen = f"https://graphhopper.com/api/1/geocode?q={origen}&key={API_KEY}"
    url_destino = f"https://graphhopper.com/api/1/geocode?q={destino}&key={API_KEY}"

    # Obtener coordenadas
    data_origen = requests.get(url_origen).json()
    data_destino = requests.get(url_destino).json()

    # Verificar si existen resultados
    if len(data_origen["hits"]) == 0 or len(data_destino["hits"]) == 0:
        print("=====================================")
        print("Error: Ciudad no encontrada.")
        print("=====================================\n")
        continue

    # Coordenadas origen
    lat_origen = data_origen["hits"][0]["point"]["lat"]
    lon_origen = data_origen["hits"][0]["point"]["lng"]

    # Coordenadas destino
    lat_destino = data_destino["hits"][0]["point"]["lat"]
    lon_destino = data_destino["hits"][0]["point"]["lng"]

    # URL de ruta
    route_url = (
        f"https://graphhopper.com/api/1/route?"
        f"point={lat_origen},{lon_origen}"
        f"&point={lat_destino},{lon_destino}"
        f"&vehicle=car"
        f"&locale=es"
        f"&instructions=true"
        f"&calc_points=true"
        f"&key={API_KEY}"
    )

    # Obtener datos de ruta
    ruta = requests.get(route_url).json()

    # Verificar respuesta
    if "paths" not in ruta:
        print("=====================================")
        print("Error al obtener la ruta.")
        print("=====================================\n")
        continue

    # Datos principales
    distancia_km = ruta["paths"][0]["distance"] / 1000

    tiempo_ms = ruta["paths"][0]["time"]

    # Convertir tiempo
    segundos_totales = int(tiempo_ms / 1000)

    horas = segundos_totales // 3600
    minutos = (segundos_totales % 3600) // 60
    segundos = segundos_totales % 60

    # Consumo estimado
    # Aproximación: 12 km por litro
    litros = distancia_km / 12

    print("\n=====================================")
    print(f"Ruta desde {origen} hasta {destino}")

    print("Distancia:",
          "{:.2f}".format(distancia_km), "km")

    print("Duración:",
          f"{horas:02}:{minutos:02}:{segundos:02}")

    print("Combustible requerido:",
          "{:.2f}".format(litros), "L")

    print("=====================================")
    print("Narrativa del viaje:")
    print("=====================================")

    # Instrucciones del viaje
    for instruccion in ruta["paths"][0]["instructions"]:

        texto = instruccion["text"]

        distancia = instruccion["distance"] / 1000

        print(f"- {texto} ({distancia:.2f} km)")

    print("=====================================\n")