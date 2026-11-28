estudiante = [
    ("Juan", 20, "Ingeniería"),
    ("María", 22, "Medicina"),
    ("Pedro", 19, "Derecho"),
    ("Ana", 21, "Arquitectura"),
]

for i in estudiante:
    if i.count("Juan") > 0:
        print(f"Nombre: {i[0]}, Edad: {i[1]}, Carrera: {i[2]}")
