# ==============================================================================
# Curso: Fundamentos de Programación (213022)
# Fase 5 - Evaluación Final POA
# Problema 4: Videoteca digital
# ==============================================================================


def contar_titulos_criterios(catalogo, umbral_calificacion, anio_limite):
    """
    Cuenta cuántos títulos del catálogo cumplen simultáneamente con:
    - Calificación mayor o igual al umbral definido.
    - Año de lanzamiento mayor o igual al año límite establecido.
    """
    contador = 0

    for titulo in catalogo:
        anio = titulo[1]
        calificacion = titulo[2]

        if calificacion >= umbral_calificacion and anio >= anio_limite:
            contador += 1

    return contador


def main():
    # Matriz con al menos 7 títulos: [Título, Año de lanzamiento, Calificación (1-10), Género]
    catalogo_videoteca = [
        ["Interestelar", 2014, 9.0, "Ciencia Ficción"],
        ["Parásitos", 2019, 8.6, "Drama"],
        ["Duna: Parte Dos", 2024, 8.8, "Ciencia Ficción"],
        ["Matrix", 1999, 8.7, "Acción"],
        ["Oppenheimer", 2023, 8.5, "Historia"],
        ["Spider-Man: A través del Spider-Verso", 2023, 8.7, "Animación"],
        ["El Padrino", 1972, 9.2, "Crimen"],
        ["Rápidos y Furiosos X", 2023, 5.8, "Acción"],
    ]

    # Definición de criterios (puedes cambiarlos o pedirlos por consola con input())
    umbral_calificacion = 8.0
    anio_limite = 2020

    # Llamado a la función
    total_cumplen = contar_titulos_criterios(
        catalogo_videoteca, umbral_calificacion, anio_limite
    )

    # Salida de resultados
    print("=== CATÁLOGO DE VIDEOTECA DIGITAL ===")
    print(f"Criterios -> Calificación >= {umbral_calificacion} y Año >= {anio_limite}")
    print(f"Total de títulos que cumplen ambos criterios: {total_cumplen}")


if __name__ == "__main__":
    main()