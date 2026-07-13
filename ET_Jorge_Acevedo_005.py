def main():
    prendas = {
        'S001': ['Polera Basica', 'polera', 'M', 'negro', 'algodon', True],
        'S002': ['Jeans Slim', 'pantalon', 'L', 'azul', 'denim', False],
        'S003': ['Chaqueta Urban', 'chaqueta', 'M', 'gris', 'poliester', True],
        'S004': ['Vestido Sol', 'vestido', 'S', 'rojo', 'lino', False],
        'S005': ['Poleron Cozy', 'poleron', 'XL', 'verde', 'algodon', True],
        'S006': ['Camisa Formal', 'camisa', 'M', 'blanco', 'algodon', False],
    }
    bodega = {
    'S001': [7990, 12],
    'S002': [19990, 0],
    'S003': [29990, 3],
    'S004': [24990, 6],
    'S005': [17990, 8],
    'S006': [14990, 2],
}
def leer_opcion():
    while True:
        try:
            print("========== MENÚ PRINCIPAL ==========")
            print("1. Unidades por categoría")
            print("2. Búsqueda de prendas por rango de precio")
            print("3. Actualizar precio de prenda")
            print("4. Agregar prenda")
            print("5. Eliminar prenda")
            print("6. Salir.")
            print("=====================================")

            opcion = int(input("Ingrese una opcion 1-6 : "))
            if opcion >= 1 and opcion <= 6:
                return opcion
            else:
                print("Ingresaste una opcion no valida. Ingresa nuevamente.")
        except ValueError as e:
            print("ingresaste un caracter o un numero que no es entero. Vuelve a intentarlo")