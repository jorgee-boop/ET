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
    while True:
        menu()
        opcion = leer_opcion()
        if opcion == 1:
            categoria = input("Ingrese categoría a consultar:  ")
            Unidades_por_categoría(prendas, bodega, categoria)        
        if opcion == 2:
            while True:
                try:
                    p_min = int(input("Ingrese precio mínimo: "))
                    p_max = int(input("Ingrese precio máximo: "))
                except ValueError as e:
                    print("Debe ingresar valores enteros")
                else:
                    if p_min >= 0 and p_min <= p_max:
                        break
                    else:
                        print("debe ser mayor que 0 y menor o igual que el precio maximo.")
            busqueda_precio(prendas, bodega, p_min, p_max)
        elif opcion == 3:
            while True:

                codigo = input("Ingrese código de la prenda: ")
                try:
                    nuevo_precio = input("Ingrese nuevo precio: ")
                except ValueError as e:
                    print("El código no existe")
                else:
                    if nuevo_precio <= 0:
                        print("Debes ingresar un valor mayor a cero")
                        continue
                estado_actualizar_precio, bodega = actualizar_precio(bodega, codigo, precio_nuevo)
                if estado_actualizar_precio:
                    print("Precio prenda Actualizado")
                else:
                    print("El codigo no existe")
                actualizar_precio = input("¿Desea actualizar otro precio (s/n)?: ")
                if actualizar_precio.upper() == "N":
                    break
        
        else:
            print("Programa finalizado.")
            break


def leer_opcion():
    while True:
        try:
            opcion = int(input("Ingrese una opcion 1-6 : "))
            if opcion >= 1 and opcion <= 6:
                return opcion
            else:
                print("Ingresaste una opcion no valida. Ingresa nuevamente.")
        except ValueError as e:
            print("ingresaste un caracter o un numero que no es entero. Vuelve a intentarlo")

def menu():
        print("========== MENÚ PRINCIPAL ==========")
        print("1. Unidades por categoría")
        print("2. Búsqueda de prendas por rango de precio")
        print("3. Actualizar precio de prenda")
        print("4. Agregar prenda")
        print("5. Eliminar prenda")
        print("6. Salir.")
        print("=====================================")

def Unidades_por_categoría(categoria, prendas, bodega):
    stock = 0
    for codigo in prendas:
        if prendas[codigo][1].upper() == categoria.upper():
            stock = stock + bodega[codigo][1]
        print(f"El total de unidades disponibles es: {stock}")

def busqueda_precio(prendas, bodega, p_min, p_max):
    precio_prendas = []
    for codigo in bodega:
        if (bodega[codigo][0] >= p_min and bodega[codigo][0] <= p_max) and  bodega[codigo][1] > 0:
            precio_prendas.append(prendas[codigo][0]+ "-"+codigo)
        if len(precio_prendas) > 0:
            precio_prendas.sort()
            print(f"Las prendas encontradas son: {precio_prendas}")
        else:
            print("No hay prendas en ese rango de precios")

def buscar_codigo(bodega, codigo):
    for clave in bodega:
        if clave.upper() == codigo.upper():
            return True
    return False
def actualizar_precio(bodega, codigo, precio_nuevo):
    if buscar_codigo(bodega, codigo):
        bodega[codigo][0] = precio_nuevo
    else:
        return False, bodega
def actualizar_precio(bodega, codigo, nuevo_precio):
    if buscar_codigo(bodega, codigo):
        bodega[codigo][0] = nuevo_precio
        return True, bodega
    else:
        return False, bodega
main()