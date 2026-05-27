# ============================================================
#   PROBLEMA 5 - Horas trabajadas por equipo (Semana laboral)
#   Curso: Fundamentos de Programación - UNAD
#   Código del curso: 213022
# ============================================================

# ------------------------------------------------------------------
# MÓDULO (FUNCIÓN): calcular_y_clasificar
# Recibe el nombre del recurso y una lista con sus horas diarias.
# Devuelve el total de horas y la clasificación de su jornada.
# ------------------------------------------------------------------
def calcular_y_clasificar(nombre, horas_dias):
    """
    Calcula el total de horas semanales de un recurso
    y determina si está en sobretiempo o en horario estándar.

    Parámetros:
        nombre      (str)  : Nombre del recurso
        horas_dias  (list) : Lista con las horas trabajadas cada día

    Retorna:
        total       (int/float) : Suma de las horas de la semana
        clasificacion (str)    : "Sobretiempo" o "Horario Estándar"
    """
    UMBRAL_HORAS = 40  # Umbral estándar de la semana laboral

    # Calculamos la suma de todas las horas de la semana
    total = sum(horas_dias)

    # Clasificamos según si supera o no el umbral
    if total > UMBRAL_HORAS:
        clasificacion = "⚠️  Sobretiempo"
    else:
        clasificacion = "✅ Horario Estándar"

    return total, clasificacion


# ------------------------------------------------------------------
# PROGRAMA PRINCIPAL
# ------------------------------------------------------------------

# Definimos la matriz con los 4 recursos y sus horas por día
# Formato: [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes]
matriz_horas = [
    ["Ana Torres",    8,  9,  10,  8,  9],   # Total: 44 horas → Sobretiempo
    ["Luis Gómez",    8,  8,   8,  8,  8],   # Total: 40 horas → Estándar
    ["María Ruiz",    7,  6,   8,  9,  7],   # Total: 37 horas → Estándar
    ["Carlos Díaz",   9, 10,   9, 10,  9],   # Total: 47 horas → Sobretiempo
]

# Encabezado del reporte
print("=" * 60)
print("       REPORTE DE HORAS TRABAJADAS - SEMANA LABORAL")
print("=" * 60)
print(f"{'Recurso':<18} {'Total Horas':>12}   {'Clasificación'}")
print("-" * 60)

# Recorremos cada fila de la matriz
for fila in matriz_horas:
    nombre    = fila[0]          # Primera columna → nombre del recurso
    horas     = fila[1:]         # Columnas 1 a 5  → horas lunes a viernes

    # Llamamos al módulo para calcular y clasificar
    total, clasificacion = calcular_y_clasificar(nombre, horas)

    # Imprimimos el resultado de cada recurso
    print(f"{nombre:<18} {total:>12} h   {clasificacion}")

print("=" * 60)
print("  Umbral estándar: 40 horas semanales")
print("=" * 60)
