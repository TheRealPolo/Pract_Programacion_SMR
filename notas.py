# crear un diccionario vacío para almacenar las notas y el nombre

alumno_datos = {}
alumno_datos["nombre"] = input("Ingrese el nombre del alumno: ")
alumno_datos["notas"] = []

asignaturas = ["Matemáticas", "Ciencias", "Historia", "Lengua"]
for asignatura in asignaturas:
    nota = float(input(f"Ingrese la nota de {asignatura}: "))
    alumno_datos["notas"].append(nota)

# Numero de aprobados y suspensos
aprobados = 0
suspensos = 0
for nota in alumno_datos["notas"]:
    if nota >= 5:
        aprobados += 1
    else:
        suspensos += 1

print(f"Datos del alumno: {alumno_datos}" "aprobados: {aprobados}, suspensos: {suspensos}")
