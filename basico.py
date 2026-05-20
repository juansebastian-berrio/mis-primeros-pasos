mis_estudiantes = [
    {"nombre": "juan", "nota": 4.5},
    {"nombre": "stiven", "nota": 2.5},
    {"nombre": "camilo", "nota": 3.8}
]

# 1. Creamos las variables vacías ANTES del ciclo
alcancia_notas = 0.0
contador_estudiantes = 0

for x in mis_estudiantes:
    # --- Tu código anterior que ya funciona ---
    if x["nota"] >= 3.0:
        print(f"Estudiante: {x['nombre']} aprobo. Nota: {x['nota']}")
    else:
        print(f"Estudiante: {x['nombre']} reprobo. Nota: {x['nota']}")
    
    # --- NUEVO: 🚨 AQUÍ ADENTRO DEL CICLO PASA LA MAGIA ---
    # Pista 1: Suma la nota del estudiante actual ('x["nota"]') a la variable alcancia_notas
    alcancia_notas += x["nota"]# 🚨 Completa aquí
    
    # Pista 2: Suma 1 a la variable contador_estudiantes en cada vuelta
    contador_estudiantes += 1 # 🚨 Completa aquí


# 2. 🚨 FUERA DEL CICLO (Sin espacios al inicio), calculamos el promedio
# Pista 3: Divide la alcancía entre el contador
promedio_salon =alcancia_notas / contador_estudiantes   # 🚨 Completa aquí

print("-----------------------------------")
print(f"El promedio total del salón es: {promedio_salon:.2f}")