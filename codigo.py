
matriz_horas = []


def registrar_recursos(datos_equipo, cantidad_recursos=5):
    dias = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes"]
    print(f"--- Registro de Horas Semanales ({cantidad_recursos} recursos) ---")
    
    for i in range(1, cantidad_recursos + 1):
        print(f"\nRecurso {i} de {cantidad_recursos}:")
        nombre = input("Ingrese el nombre del empleado: ").strip()
        while not nombre:
            nombre = input("El nombre no puede estar vacío. Ingrese el nombre del recurso: ").strip()
            
        
        fila_recurso = [nombre]
        
        for dia in dias:
            while True:
                try:
                    horas = float(input(f"  Ingrese las horas trabajadas el día {dia}: "))
                    
                    
                    if horas < 0:
                        print("  Valor no válido: no se tienen en cuenta valores negativos. Por favor, ingrese un valor positivo.")
                        continue
                        
                    fila_recurso.append(horas)
                    break
                except ValueError:
                    print("  Entrada inválida. Por favor, ingrese un valor numérico positivo.")
                    
        
        datos_equipo.append(fila_recurso)


def procesar_jornadas(datos_equipo):
    resultados = []
    
    for recurso in datos_equipo:
        nombre = recurso[0]
        total_horas = sum(recurso[1:])
        
        
        if total_horas > 40:
            clasificacion = "Sobretiempo"
        else:
            clasificacion = "Horario estándar"
            
        resultados.append((nombre, total_horas, clasificacion))
        
    return resultados


registrar_recursos(matriz_horas, cantidad_recursos=5)


reporte_semanal = procesar_jornadas(matriz_horas)


print("\n" + f"{'Recurso':<18} | {'Total Horas':<12} | {'Clasificación'}")
print("-" * 55)
for nombre, total, estado in reporte_semanal:
    print(f"{nombre:<18} | {total:<12g} | {estado}")