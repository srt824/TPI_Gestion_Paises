

from datos import guardar_paises
from operaciones import agregar_pais
from operaciones import actualizar_pais
from operaciones import buscar_pais
from operaciones import filtrar_por_continente
from operaciones import filtrar_por_rango_poblacion
from operaciones import filtrar_por_rango_superficie
from operaciones import ordenar_paises
from operaciones import mostrar_estadisticas
from operaciones import mostrar_paises


def mostrar_menu_principal():
    print("\nSistema de Gestión de Países")
    print("1. Agregar país")
    print("2. Actualizar población y superficie")
    print("3. Buscar país por nombre")
    print("4. Filtrar países")
    print("5. Ordenar países")
    print("6. Mostrar estadísticas")
    print("7. Mostrar todos los países")
    print("8. Salir")


def menu_filtros(paises):
    while True:
        print("\nFiltrar países:")
        print("1. Por continente")
        print("2. por rango de población")
        print("3. Por rango de superficie")
        print("4. Volver al menú principal")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            filtrar_por_continente(paises)
        elif opcion == "2":
            filtrar_por_rango_poblacion(paises)
        elif opcion == "3":
            filtrar_por_rango_superficie(paises)
        elif opcion == "4":
            break
        else:
            print("Opción inválida.")


def ejecutar_menu(paises, archivo_csv):
    while True:
        mostrar_menu_principal()

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            se_agrego = agregar_pais(paises)

            if se_agrego:
                guardar_paises(archivo_csv, paises)
        
        elif opcion == "2":
            se_actualizo = actualizar_pais(paises)

            if se_actualizo:
                guardar_paises(archivo_csv, paises)

        elif opcion == "3":
            buscar_pais(paises)

        elif opcion == "4":
            menu_filtros(paises)

        elif opcion == "5":
            ordenar_paises(paises)
        
        elif opcion == "6":
            mostrar_estadisticas(paises)

        elif opcion == "7":
            mostrar_paises(paises)

        elif opcion == "8":
            print("Programa finalizado.")
            break

        else:
            print("Opción inválida. Intente nuevamente.")
