

from validaciones import normalizar_texto
from validaciones import leer_texto_obligatorio
from validaciones import leer_entero_positivo


def mostrar_paises(paises):
    if len(paises) == 0:
        print("No hay países para mostrar.")
        return
    
    print("\nListado de países:")
    print("--------------------------------")

    for pais in paises:
        print(
            f"Nombre: {pais['nombre']} | "
            f"Población: {pais['poblacion']} | "
            f"Superficie: {pais['superficie']} km² |"
            f"Continente: {pais['continente']}"
        )

    print("--------------------------------")


def buscar_paises_por_nombre(paises, nombre_buscado):
    resultados = []
    nombre_buscado_normalizado = normalizar_texto(nombre_buscado)

    for pais in paises:
        nombre_pais_normalizado = normalizar_texto(pais["nombre"])

        if nombre_buscado_normalizado in nombre_pais_normalizado:
            resultados.append(pais)

    return resultados


def existe_pais(paises, nombre):
    nombre_normalizado = normalizar_texto(nombre)

    for pais in paises:
        if normalizar_texto(pais["nombre"]) == nombre_normalizado:
            return True
        
    return False


def agregar_pais(paises):
    print("\nAgregar país")

    nombre = leer_texto_obligatorio("Ingrese el nombre del país: ")
    nombre = nombre.strip().capitalize()

    if existe_pais(paises, nombre):
        print("Error: ese país ya existe en el sistema.")
        return False
    
    poblacion = leer_entero_positivo("Ingrese la población: ")
    superficie = leer_entero_positivo("Ingrese la superficie en km²: ")

    continente = leer_texto_obligatorio("Ingrese el continente: ")
    continente = continente.strip().capitalize()


    nuevo_pais = {
        "nombre": nombre,
        "poblacion": poblacion,
        "superficie": superficie,
        "continente": continente
    }

    paises.append(nuevo_pais)

    print("País agregado correctamente.")
    return True


def seleccionar_pais(paises, texto_busqueda):
    resultados = buscar_paises_por_nombre(paises, texto_busqueda)

    if len(resultados) == 0:
        print("No se encontraron países con ese nombre.")
        return None
    
    if len(resultados) == 1:
        return resultados[0]
    
    print("\nSe encontraron varios países:")

    indice = 1

    for pais in resultados:
        print(f"{indice}. {pais['nombre']}")
        indice += 1

    while True:
        try:
            opcion = int(input("Seleccione el número del país: "))

            if opcion >= 1 and opcion <= len(resultados):
                return resultados[opcion - 1]
            else:
                print("Opción fuera de rango.")

        except ValueError:
            print("Debe ingresar un número válido.")


def actualizar_pais(paises):
    print("\nActualizar país")
    nombre = leer_texto_obligatorio("Ingrese el nombre del país a actualizar: ")
    pais = seleccionar_pais(paises, nombre)

    if pais is None:
        return False
    
    print(f"País seleccionado: {pais['nombre']}")

    nueva_poblacion = leer_entero_positivo("Ingrese la nueva población: ")
    nueva_superficie = leer_entero_positivo("Ingrese la nueva superficie en km²: ")

    pais["poblacion"] = nueva_poblacion
    pais["superficie"] = nueva_superficie

    print("Datos actualizados correctamente.")
    return True


def buscar_pais(paises):
    print("\nBuscar país")

    nombre = leer_texto_obligatorio("Ingrese el nombre o parte del nombre: ")
    resultados = buscar_paises_por_nombre(paises, nombre)

    if len(resultados) == 0:
        print("No se encontraron resultados.")
    else:
        mostrar_paises(resultados)

# Filtros

def filtrar_por_continente(paises):
    continente = leer_texto_obligatorio("Ingrese el continente: ")
    continente_normalizado = normalizar_texto(continente)

    resultados = []

    for pais in paises:
        if normalizar_texto(pais["continente"]) == continente_normalizado:
            resultados.append(pais)

    if len(resultados) == 0:
        print("No se encontraron países en ese continente.")
    else:
        mostrar_paises(resultados)


def filtrar_por_rango_poblacion(paises):
    minimo = leer_entero_positivo("Ingrese la población mínima: ")
    maximo = leer_entero_positivo("Ingrese la población máxima: ")

    if minimo > maximo:
        print("Error: el mínimo no puede ser mayor que el máximo.")
        return
    
    resultados = []

    for pais in paises:
        if minimo <= pais["poblacion"] <= maximo:
            resultados.append(pais)

    if len(resultados) == 0:
        print("No se encontraron países en ese rango de población.")
    else:
        mostrar_paises(resultados)


def filtrar_por_rango_superficie(paises):
    minimo = leer_entero_positivo("Ingrese la superficie mínima: ")
    maximo = leer_entero_positivo("Ingrese la superficie máxima: ")

    if minimo > maximo:
        print("Error: el mínimo no puede ser mayor que el máximo.")
        return
    
    resultados = []

    for pais in paises:
        if minimo <= pais["superficie"] <= maximo:
            resultados.append(pais)

    if len(resultados) == 0:
        print("No se encontraron países en ese rango de superficie.")
    else:
        mostrar_paises(resultados)

# Ordenamiento

def ordenar_paises(paises):
    if len(paises) == 0:
        print("No hay países para ordenar.")
        return
    
    print("\nOrdenar países")
    print("1. Por nombre")
    print("2. Por población")
    print("3. Por superficie")

    opcion_campo = input("Seleccione el criterio de ordenamiento: ")

    if opcion_campo == "1":
        campo = "nombre"
    elif opcion_campo == "2":
        campo = "poblacion"
    elif opcion_campo == "3":
        campo = "superficie"
    else:
        print("Opción inválida.")
        return
    
    print("\nTipo de orden:")
    print("1. Ascendente")
    print("2. Descendente")

    opcion_orden = input("Seleccione una opción: ")

    if opcion_orden == "1":
        descendente = False
    elif opcion_orden == "2":
        descendente = True
    else:
        print("Opción inválida.")
        return
    
    paises_ordenados = sorted(
        paises,
        key=lambda pais: pais[campo],
        reverse=descendente
    )

    mostrar_paises(paises_ordenados)

# Estadística

def mostrar_estadisticas(paises):
    if len(paises) == 0:
        print("No hay datos para calcular estadísticas.")
        return
    
    pais_mayor_poblacion = paises[0]
    pais_menor_poblacion = paises[0]

    suma_poblacion = 0
    suma_superficie = 0

    cantidad_por_continente = {}

    for pais in paises:
        suma_poblacion += pais["poblacion"]
        suma_superficie += pais["superficie"]

        if pais["poblacion"] > pais_mayor_poblacion["poblacion"]:
            pais_mayor_poblacion = pais

        if pais["poblacion"] < pais_menor_poblacion["poblacion"]:
            pais_menor_poblacion = pais

        continente = pais["continente"]

        if continente in cantidad_por_continente:
            cantidad_por_continente[continente] += 1
        else:
            cantidad_por_continente[continente] = 1

    promedio_poblacion = suma_poblacion / len(paises)
    promedio_superficie = suma_superficie / len(paises)

    print("\nEstadísticas")
    print("------------------------------")

    print("País con mayor población:", pais_mayor_poblacion["nombre"], "-", pais_mayor_poblacion["poblacion"])
    print("País con menor población:", pais_menor_poblacion["nombre"], "-", pais_menor_poblacion["poblacion"])

    print("Promedio de población:", round(promedio_poblacion, 2))
    print("Promedio de superficie:", round(promedio_superficie, 2), "km²")

    print("\nCantidad de países por continente:")

    for continente in cantidad_por_continente:
        print(continente + ":", cantidad_por_continente[continente])

    print("------------------------------")