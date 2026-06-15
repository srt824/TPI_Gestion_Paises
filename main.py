

from datos import cargar_paises
from menus import ejecutar_menu

ARCHIVO_CSV = "paises.csv"

def main():
    paises = cargar_paises(ARCHIVO_CSV)
    ejecutar_menu(paises, ARCHIVO_CSV)

main()