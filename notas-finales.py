estudiante = [
    {"nombre": "juan", "nota": 4.5},
    {"nombre": "stiven", "nota": 3.0},
    {"nombre": "camilo", "nota": 2.8}
]

total_notas=0
mejor_estudiante = estudiante[0]

for estudiante in estudiante:
    total_notas += estudiante["nota"]
    if estudiante ["nota"] > mejor_estudiante["nota"]:
      mejor_estudiante = estudiante

      promedio = total_notas /len(estudiante)

      print("--- REPORTE DE NOTAS ---")
print(f"El promedio del grupo es: {promedio:.2f}")
print(f"El estudiante con mayor nota es: {mejor_estudiante['nombre']} con {mejor_estudiante['nota']}")