# Sistema de Gestión - Librería LecturaViva

# Constantes del negocio
DESCUENTO_VOLUMEN = 0.10      # 10% si lleva 3 o más libros
CANTIDAD_MIN_DESCUENTO = 3
UMBRAL_STOCK_BAJO = 3         # Aviso cuando queden 3 o menos
IVA = 0.15                    # 15% de impuesto

# validacion que ingresen un numero valido
def pedir_numero_positivo(mensaje, es_entero=False):
    # Repite hasta que el usuario escriba un número válido >= 0
    while True:
        try:
            dato = input(mensaje).strip()
            valor = int(dato) if es_entero else float(dato)
            if valor < 0:
                print("Error: no se permiten números negativos.")
            else:
                return valor
        except ValueError:
            print("Error: ingresa un número válido.")

#for para evitar codigo repetidos 

def buscar_libro_por_codigo(catalogo, codigo):
    for libro in catalogo:
        if libro["codigo"].upper() == codigo.upper():
            return libro
    return None

def ejecutar_sistema():
    catalogo_libros = []

    while True:
        print("\n--- LIBRERÍA LECTURAVIVA ---")
        print("1. Registrar libro")
        print("2. Cargar datos de prueba")
        print("3. Registrar venta")
        print("4. Ver reporte y estadísticas")
        print("0. Salir")

        opcion = input("Elige una opción: ").strip()

        if opcion == "0":
            print("Saliendo del sistema...")
            break
        else:
            print("Opción en construcción...")




if __name__ == "__main__":
    ejecutar_sistema()

    