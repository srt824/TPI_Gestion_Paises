

# TPI - Gestión de Datos de Países en Python

## Descripción

Este proyecto fue realizado para la materia Programación 1. Consiste en un sistema de consola desarrollado en Python que permite gestionar datos de países utilizando un archivo CSV como fuente de información.

Cada país contiene nombre, población, superficie y continente. A partir de esos datos, el programa permite realizar búsquedas, filtros, ordenamientos y estadísticas básicas.

## Objetivo

El objetivo del trabajo es aplicar los temas vistos durante la cursada, especialmente listas, diccionarios, funciones, condicionales, ciclos, manejo de archivos CSV y validaciones de datos ingresados por el usuario.

## Funcionalidades

El sistema permite:

- Agregar un nuevo país.
- Actualizar la población y superficie de un país.
- Buscar países por nombre.
- Filtrar países por continente.
- Filtrar países por rango de población.
- Filtrar países por rango de superficie.
- Ordenar países por nombre, población o superficie.
- Mostrar estadísticas generales.

## Organización del código

El programa fue dividido en varios archivos para mantener el código más ordenado:

- main.py: inicia el programa.
- datos.py: carga y guarda la información del archivo CSV.
- validaciones.py: contiene funciones para validar datos.
- operaciones.py: contiene las funciones principales del sistema.
- menus.py: organiza los menús de opciones.

## Cómo ejecutar el programa

1. Descargar o clonar el repositorio.
2. Abrir la carpeta del proyecto en Visual Studio Code o en otro editor.
3. Verificar que el archivo paises.csv se encuentre en la misma carpeta que los archivos .py.
4. Abrir una terminal en la carpeta del proyecto.
5. Ejecutar el siguiente comando:

python main.py

Luego se mostrará el menú principal del sistema.

# Menú Principal

Al ejecutar el programa, se muestra el siguiente menú:

Sistema de Gestión de Países
1. Agregar país
2. Actualizar población y superficie
3. Buscar país por nombre
4. Filtrar países
5. Ordenar países
6. Mostrar estadísticas
7. Mostrar todos los países
8. Salir

El usuario debe ingresar el número correspondiente a la opción que desea utilizar.

# Ejemplos de entradas y salidas

## Ejemplo 1: mostrar todos los países

Entrada del usuario: 7

Salida esperada:

Listado de países:
Nombre: Argentina | Población: 45376763 | Superficie: 2780400 km² | Continente: America
Nombre: Brasil | Población: 213993437 | Superficie: 8515767 km² | Continente: America
Nombre: Alemania | Población: 83149300 | Superficie: 357022 km² | Continente:
Europa

## Ejemplo 2: buscar un país por nombre

Entrada del usuario: 3

Ingrese el nombre o parte del nombre: arg

Salida esperada:

Listado de países:
Nombre: Argentina | Población: 45376763 | Superficie: 2780400 km² | Continente: America

## Ejemplo 3: Filtrar países por continente

Entrada del usuario: 4 - 1

Ingrese el continente: Europa

Salida esperada:

Listado de países:
Nombre: Alemania | Población: 83149300 | Superficie: 357022 km² | Continente:Europa
Nombre: Francia | Población: 67750000 | Superficie: 551695 km² | Continente: Europa
Nombre: Italia | Población: 58853482 | Superficie: 301340 km² | Continente: Europa

## Ejemplo 4: Agregar un país

Entrada del usuario: 1

Ingrese el nombre del país: Portugal
Ingrese la población: 10700000
Ingrese la superficie en km²: 92226
Ingrese el continente: Europa

Salida esperada:

País agregado correctamente.

## Ejemplo 5: Actualizar 1 país

entrada del usuario: 2

Ingrese el nombre del país a actualizar: Portugal
Ingrese la nueva población: 10800000
Ingrese la nueva superficie en km²: 92226

Salida esperada:

Datos actualizados correctamente.

## Ejemplo 6: Ordenar países por población

Entrada del usuario: 5 - 2 - 2

En este caso, el usuario selecciona:

Ordenar países.
Ordenar por población.
Orden descendente.

Salida esperada:

Listado de países:
Nombre: China | Población: 1412000000 | Superficie: 9596961 km² | Continente: Asia
Nombre: Brasil | Población: 213993437 | Superficie: 8515767 km² | Continente: America
Nombre: Japón | Población: 125800000 | Superficie: 377975 km² | Continente: Asia

## Ejemplo 7: Mostrar estadísticas

Entrada del usuario: 6

Salida esperada:

Estadísticas
País con mayor población: China - 1412000000
País con menor población: Portugal - 10700000
Promedio de población: 170000000.25
Promedio de superficie: 2450000.50 km²

Cantidad de países por continente:
America: 4
Asia: 2
Europa: 5
Africa: 2
Oceania: 1


## Validaciones implementadas

El programa incluye validaciones básicas para evitar errores durante la ejecución:
No permite ingresar campos vacíos.
No permite ingresar números negativos o iguales a cero en población y superficie.
Controla errores al leer datos incorrectos desde el archivo CSV.
Informa cuando una búsqueda no tiene resultados.
Informa cuando un filtro no encuentra países.
Evita que el programa se cierre si el usuario ingresa una opción inválida.


## Participación de los integrantes
Integrante 1: Santiago Torres
Participó en:
- Desarrollo de funciones principales.
- Implementación de búsquedas y filtros.
- Desarrollo de ordenamientos y estadísticas.
- Pruebas del programa en consola.



Integrante 2: Nicolás Freites
Participó en:
- Organización del proyecto en archivos.
- Implementación de lectura y escritura del archivo CSV.
- Elaboración del README.
- Elaboración del informe y capturas de pantalla.


## Links del proyecto

- *Repositorio GitHub:* https://github.com/srt824/TPI_Gestion_Paises
- *Video demostrativo:* [Trabajo Práctico Integrador - Programación I](https://www.youtube.com/watch?v=8fUn8D8GD-U)
- *Documentación PDF:* [TPI_programacion_informe.pdf](./TPI_programacion_informe.pdf)