mis_estudiantes = [
    {"nombre": "juan", "nota": 4.5},
    {"nombre":"stiven", "nota":2.5}
]

for x in mis_estudiantes:
    if x["nota"] >=3.0:
     print(f"Estudiante: {x['nombre']} aprobo Nota: {x['nota']}")

    else:
      print(f"Estudiante: {x['nombre']} reprobo Nota: {x['nota']}")