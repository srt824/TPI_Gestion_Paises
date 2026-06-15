

def normalizar_texto(texto):
    return texto.strip().lower()
    


def leer_texto_obligatorio(mensaje):
    while True:
        texto = input(mensaje).strip()

        if texto == "":
            print("Error: el campo no puede estar vacío.")
        else:
            return texto
        

def leer_entero_positivo(mensaje):
    while True:
        try:
            valor = int(input(mensaje))

            if valor <= 0:
                print("Error: el valor debe ser mayor a cero.")
            else:
                return valor
        except ValueError:
            print("Error: debe ingresar un número entero válido.")
            