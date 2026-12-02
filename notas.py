# crear un diccionario vacío para almacenar las notas y el nombre

alumno_datos = {}
alumno_datos["nombre"] = input("Ingrese el nombre del alumno: ")
alumno_datos["notas"] = []

asignaturas = ["Lengua", "Matemáticas", "Física y Química", "Tecnología", "Ámbito Experimental", "Inglés", "Educación Física y Computación"]
for asignatura in asignaturas:
    nota = float(input(f"Ingrese la nota de {asignatura}: "))
    alumno_datos["notas"].append(nota)

# Numero de aprobados y suspensos
aprobados = sum(1 for nota in alumno_datos["notas"] if nota >= 5)
suspensos = len(alumno_datos["notas"]) - aprobados


print(f"Datos del alumno: {alumno_datos}, aprobados: {aprobados}, suspensos: {suspensos}")
