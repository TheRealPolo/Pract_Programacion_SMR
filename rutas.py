Rutas = [
    ("Madrid", 40.4165, -3.70256),
    ("Barcelona", 41.3851, 2.1734),
    ("Valencia", 39.4699, -0.3763),
    ("Sevilla", 37.3886, -5.9823),
    # Madrid repetido
    ("Madrid", 40.4165, -3.70256),
]

# 1. Mostrar el numero de registros en la lista
print("Número de registros en la lista:", len(Rutas))

# 2. Imprimir la info de cada ciudad en la lista
print("\nInformación de cada ciudad:")
for ciudad in Rutas:
    print(f"Ciudad: {ciudad[0]} --> Latitud: {ciudad[1]}, Longitud: {ciudad[2]}")

# 3. Pedir al usuario que ingrese una ciudad e imprimir su primera aparición en la lista
ciudad_seleccionada = input("\nIngrese el nombre de una ciudad para buscar: ")

# Encontrar la primera aparición de la ciudad
for i, ruta in enumerate(Rutas):
    if ruta[0] == ciudad_seleccionada:
        print(f"Primera aparición de {ciudad_seleccionada} en la lista (índice {i}):")
        break
    else:
        print(f"¡¡¡SOLO HAY 5 CIUDADES EN LA LISTA Y UNA DE ELLAS ES REPETIDA!!!.")
        break

# 4. Mostrar el índice y los datos completos de la ciudad si existe en la lista, o un mensaje de error si no existe y lo vuelve a pedir
while True:
    ciudad_seleccionada2 = input("\nIngrese el nombre de una ciudad para buscar: ")
    encontrado = False
    for i, ruta in enumerate(Rutas):
        if ruta[0] == ciudad_seleccionada2:
            print(f"Ciudad encontrada: {ruta[0]} --> Latitud: {ruta[1]}, Longitud: {ruta[2]} (índice {i})")
            encontrado = True
            break
    if not encontrado:
        print(f"QUE {ciudad_seleccionada2} NO EXISTE, MIRA QUE TE LO TENG0 DICHO DE ANTES...")
        continue
