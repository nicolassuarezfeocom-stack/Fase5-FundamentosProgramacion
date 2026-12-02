"""
===============================================================================
  FASE 5 - EVALUACIÓN FINAL POA
  Fundamentos de Programación - 213022
  Universidad Nacional Abierta y a Distancia (UNAD)
  Estudiante: Nicolás Suárez Feo
  Problema elegido: Problema 5 - Horas trabajadas por un equipo
===============================================================================
"""

def crear_matriz_horas():
    matriz = [
        ["Carlos Ramírez",    8, 9, 8, 10, 9],
        ["Ana Martínez",      7, 7, 8,  7, 6],
        ["Luis García",       9, 8, 9,  9, 8],
        ["María López",       6, 7, 7,  6, 7],
        ["Pedro Sánchez",    10, 9, 9, 10, 8],
        ["Sofía Torres",      8, 8, 8,  8, 8],
    ]
    return matriz


def calcular_total_horas(horas_diarias):
    total = 0
    for horas in horas_diarias:
        total += horas
    return total


def clasificar_jornada(total_horas):
    if total_horas > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"
    return clasificacion


def mostrar_encabezado():
    print("=" * 70)
    print("  FASE 5 - EVALUACIÓN FINAL POA")
    print("  Fundamentos de Programación - UNAD")
    print("  Estudiante: Nicolás Suárez Feo")
    print("  Problema 5: Horas trabajadas por un equipo")
    print("=" * 70)
    print()


def mostrar_tabla_datos(matriz):
    dias = ["Lun", "Mar", "Mié", "Jue", "Vie"]
    print(f"{'Recurso':<20}", end="")
    for dia in dias:
        print(f"{dia:>6}", end="")
    print()
    print("-" * 50)
    for fila in matriz:
        nombre = fila[0]
        horas = fila[1:]
        print(f"{nombre:<20}", end="")
        for h in horas:
            print(f"{h:>6}", end="")
        print()
    print()


def generar_informe(matriz):
    print(f"{'Recurso':<20} {'Total Horas':>12} {'Clasificación':>20}")
    print("-" * 55)
    totales = []
    clasificaciones = []
    for fila in matriz:
        nombre = fila[0]
        horas_diarias = fila[1:]
        total = calcular_total_horas(horas_diarias)
        totales.append(total)
        clasificacion = clasificar_jornada(total)
        clasificaciones.append(clasificacion)
        print(f"{nombre:<20} {total:>12} {clasificacion:>20}")
    print("-" * 55)
    return totales, clasificaciones


def mostrar_estadisticas(matriz, totales, clasificaciones):
    print("\n" + "=" * 55)
    print("  ESTADÍSTICAS DEL EQUIPO")
    print("=" * 55)
    promedio = sum(totales) / len(totales)
    maximo = max(totales)
    minimo = min(totales)
    print(f"  Promedio de horas semanales: {promedio:.1f}")
    print(f"  Mayor cantidad de horas:    {maximo}")
    print(f"  Menor cantidad de horas:    {minimo}")
    en_sobretiempo = 0
    en_estandar = 0
    for clasif in clasificaciones:
        if clasif == "Sobretiempo":
            en_sobretiempo += 1
        else:
            en_estandar += 1
    print(f"\n  Recursos en Sobretiempo:    {en_sobretiempo}")
    print(f"  Recursos en Horario estándar: {en_estandar}")
    for i in range(len(totales)):
        if totales[i] == maximo:
            print(f"\n  Recurso con más horas: {matriz[i][0]} ({maximo}h)")
            break
    print("=" * 55)


def main():
    mostrar_encabezado()
    matriz = crear_matriz_horas()
    print("DATOS DE HORAS TRABAJADAS POR DÍA:")
    print()
    mostrar_tabla_datos(matriz)
    print("INFORME DE JORNADA LABORAL:")
    print()
    totales, clasificaciones = generar_informe(matriz)
    mostrar_estadisticas(matriz, totales, clasificaciones)
    print("\n  Programa finalizado exitosamente.")
    print()


if __name__ == "__main__":
    main()
