

import csv


def cargar_paises(nombre_archivo):
    paises = []

    try:
        with open(nombre_archivo, mode="r", encoding="utf-8-sig") as archivo:
            lector = csv.DictReader(archivo)

            for fila in lector:
                try:
                    pais = {
                        "nombre": fila["nombre"].strip(),
                        "poblacion": int(fila["poblacion"]),
                        "superficie": int(fila["superficie"]),
                        "continente": fila["continente"].strip()
                    }

                    paises.append(pais)
                except:
                    print("Se encontró una fila con datos incorrectos y fue ignorada.")

    except FileNotFoundError:
        print("No se encontró el archivo CSV.")

    return paises


def guardar_paises(nombre_archivo, paises):
    with open(nombre_archivo, "w", encoding="utf-8", newline="") as archivo:
        escritor = csv.writer(archivo)

        escritor.writerow(["nombre", "poblacion", "superficie", "continente"])

        for pais in paises:
            escritor.writerow([
                pais["nombre"],
                pais["poblacion"],
                pais["superficie"],
                pais["continente"]
            ])


            