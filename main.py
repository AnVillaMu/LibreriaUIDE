"""
Sistema de Gestión - Librería LecturaViva
Proyecto Integrador de Lógica de Programación
Descripción: Control de inventario, ventas con descuento por volumen y análisis de lectura.
"""

# ==============================================================================
# CONSTANTES DEL NEGOCIO (Unidad 2: Manejo de datos)
# ==============================================================================
DESCUENTO_VOLUMEN = 0.10      # 10% de descuento si lleva 3 o más libros
CANTIDAD_MIN_DESCUENTO = 3    # Mínimo de libros para aplicar el descuento
UMBRAL_STOCK_BAJO = 3         # Aviso cuando queden 3 o menos ejemplares
IVA = 0.15                    # 15% de impuesto


# ==============================================================================
# FUNCIONES AUXILIARES Y VALIDACIONES (Unidad 3 y 4)
# ==============================================================================

def pedir_numero_positivo(mensaje, es_entero=False):
    """Pide un número por teclado y repite hasta que sea válido y mayor o igual a 0."""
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


def buscar_libro_por_codigo(catalogo, codigo):
    """Recorre la lista del catálogo para encontrar un libro por su código único."""
    for libro in catalogo:
        if libro["codigo"].upper() == codigo.upper():
            return libro
    return None


def clasificar_estado_stock(stock):
    """Evalúa con condicionales si el inventario está disponible, crítico o agotado."""
    if stock == 0:
        return "AGOTADO"
    elif stock <= UMBRAL_STOCK_BAJO:
        return "STOCK CRÍTICO"
    else:
        return "DISPONIBLE"


# ==============================================================================
# MÓDULOS PRINCIPALES DEL SISTEMA (Unidad 4: Programación modular)
# ==============================================================================

def registrar_libro(catalogo):
    """Solicita los datos de un libro nuevo y lo guarda como diccionario en la lista."""
    print("\n--- NUEVO LIBRO ---")
    codigo = input("Código (ej. LIB01): ").strip().upper()
    if not codigo:
        codigo = f"LIB{len(catalogo) + 1:02d}"

    # Evitar códigos duplicados en el inventario
    if buscar_libro_por_codigo(catalogo, codigo) is not None:
        print("Ese código ya está registrado.")
        return

    titulo = input("Título: ").strip() or "Sin título"
    autor = input("Autor: ").strip() or "Anónimo"

    print("Género: [1] Tecnología  [2] Novela  [3] Ciencia  [4] Desarrollo Personal")
    op_gen = input("Selecciona (1-4): ").strip()
    generos = {"1": "Tecnología", "2": "Novela", "3": "Ciencia", "4": "Desarrollo Personal"}
    genero = generos.get(op_gen, "General")

    op_fmt = input("Formato: [1] Físico  [2] Digital: ").strip()
    formato = "Digital" if op_fmt == "2" else "Físico"

    precio = pedir_numero_positivo("Precio ($): ", es_entero=False)
    stock = pedir_numero_positivo("Stock inicial: ", es_entero=True)

    # Guardamos el registro estructurado dentro de la lista principal
    catalogo.append({
        "codigo": codigo,
        "titulo": titulo,
        "autor": autor,
        "genero": genero,
        "formato": formato,
        "precio": round(precio, 2),
        "stock": stock,
        "vendidos": 0
    })
    print(f"Libro '{titulo}' guardado con éxito.")


def cargar_catalogo_demo(catalogo):
    """Carga 6 libros de ejemplo para hacer pruebas rápidas sin digitar todo."""
    if catalogo:
        print("El catálogo ya tiene libros cargados.")
        return

    ejemplos = [
        ("LIB01", "Cien Años de Soledad", "G. García Márquez", "Novela", "Físico", 18.50, 8, 14),
        ("LIB02", "Python para Todos", "Raúl González", "Tecnología", "Digital", 12.00, 20, 22),
        ("LIB03", "Hábitos Atómicos", "James Clear", "Desarrollo Personal", "Físico", 21.00, 2, 19),
        ("LIB04", "Breves Respuestas", "Stephen Hawking", "Ciencia", "Físico", 16.00, 5, 9),
        ("LIB05", "IA en la Actualidad", "Kai-Fu Lee", "Tecnología", "Físico", 22.50, 3, 15),
        ("LIB06", "1984", "George Orwell", "Novela", "Digital", 9.50, 15, 11),
    ]

    for cod, tit, aut, gen, fmt, pre, stk, ven in ejemplos:
        catalogo.append({
            "codigo": cod,
            "titulo": tit,
            "autor": aut,
            "genero": gen,
            "formato": fmt,
            "precio": pre,
            "stock": stk,
            "vendidos": ven
        })
    print("Se cargaron 6 libros de prueba.")


def registrar_venta(catalogo):
    """Procesa la venta de un libro, aplica descuentos/IVA y actualiza el stock."""
    if not catalogo:
        print("No hay libros en el catálogo.")
        return

    codigo = input("\nCódigo del libro a vender: ").strip()
    libro = buscar_libro_por_codigo(catalogo, codigo)

    if libro is None:
        print("Código no encontrado.")
        return

    if libro["stock"] == 0:
        print("Libro agotado.")
        return

    print(f"Libro: {libro['titulo']} | Precio: ${libro['precio']:.2f} | Disponibles: {libro['stock']}")
    cantidad = pedir_numero_positivo("Cantidad a vender: ", es_entero=True)

    # Validar cancelación o falta de existencias antes de cobrar
    if cantidad == 0:
        print("Operación cancelada.")
        return
    if cantidad > libro["stock"]:
        print(f"Stock insuficiente. Solo quedan {libro['stock']} unidades.")
        return

    # Cálculos financieros de la venta
    subtotal = libro["precio"] * cantidad
    descuento = subtotal * DESCUENTO_VOLUMEN if cantidad >= CANTIDAD_MIN_DESCUENTO else 0.0
    total = (subtotal - descuento) * (1 + IVA)

    # Actualización del inventario y contador de ventas
    libro["stock"] -= cantidad
    libro["vendidos"] += cantidad

    print(f"\nSubtotal: ${subtotal:.2f} | Descuento: -${descuento:.2f} | Total con IVA: ${total:.2f}")
    print(f"Stock restante: {libro['stock']} ({clasificar_estado_stock(libro['stock'])})")


def buscar_libro_texto(catalogo):
    """Filtra libros buscando coincidencias parciales en el título o el género."""
    if not catalogo:
        print("El catálogo está vacío.")
        return

    termino = input("\nEscribe título o género a buscar: ").strip().lower()
    encontrados = [
        l for l in catalogo
        if termino in l["titulo"].lower() or termino in l["genero"].lower()
    ]

    if not encontrados:
        print("No hubo coincidencias.")
        return

    print(f"\nSe encontraron {len(encontrados)} coincidencia(s):")
    for l in encontrados:
        print(f"[{l['codigo']}] {l['titulo']} - {l['genero']} ({l['formato']}) | ${l['precio']:.2f} | Stock: {l['stock']}")


def generar_reporte(catalogo):
    """Ordena el inventario por demanda, muestra la tabla y calcula estadísticas."""
    if not catalogo:
        print("El catálogo está vacío.")
        return

    # Ordenar los libros de mayor a menor según la cantidad vendida
    catalogo_ordenado = sorted(catalogo, key=lambda x: x["vendidos"], reverse=True)

    print("\n" + "-" * 82)
    print(f"{'CÓDIGO':<8} {'TÍTULO':<25} {'FORMATO':<10} {'STOCK':<7} {'VENDIDOS':<9} {'ESTADO'}")
    print("-" * 82)

    for libro in catalogo_ordenado:
        estado = clasificar_estado_stock(libro["stock"])
        print(f"{libro['codigo']:<8} {libro['titulo'][:24]:<25} {libro['formato']:<10} "
              f"{libro['stock']:<7} {libro['vendidos']:<9} {estado}")

    print("-" * 82)

    # Acumuladores para analizar patrones por género y formato
    por_genero = {}
    por_formato = {"Físico": 0, "Digital": 0}
    total_vendidos = 0
    ingresos = 0.0

    for libro in catalogo_ordenado:
        total_vendidos += libro["vendidos"]
        ingresos += libro["vendidos"] * libro["precio"]
        por_genero[libro["genero"]] = por_genero.get(libro["genero"], 0) + libro["vendidos"]
        por_formato[libro["formato"]] = por_formato.get(libro["formato"], 0) + libro["vendidos"]

    print("\nVentas por género:")
    for gen, cant in por_genero.items():
        print(f" - {gen}: {cant} unidades")

    print("\nComparativa Físico vs Digital:")
    for fmt, cant in por_formato.items():
        pct = (cant / total_vendidos * 100) if total_vendidos > 0 else 0
        print(f" - {fmt}: {cant} unidades ({pct:.1f}%)")

    print(f"\nIngresos acumulados: ${ingresos:.2f} | Proyección trimestral: ${ingresos * 3:.2f}")

    # Mostrar alerta rápida si algún título necesita reposición
    urgentes = [l["titulo"] for l in catalogo_ordenado if l["stock"] <= UMBRAL_STOCK_BAJO]
    if urgentes:
        print("Alertas de reposición:", ", ".join(urgentes))


# ==============================================================================
# MENÚ PRINCIPAL (Unidad 3: Bucle while y estructuras condicionales)
# ==============================================================================

def ejecutar_sistema():
    """Controla la navegación principal del programa."""
    catalogo_libros = []

    while True:
        print("\n--- LIBRERÍA LECTURAVIVA ---")
        print("1. Registrar libro")
        print("2. Cargar datos de prueba")
        print("3. Registrar venta")
        print("4. Ver reporte y estadísticas")
        print("5. Buscar libro por título o género")
        print("0. Salir")

        opcion = input("Elige una opción: ").strip()

        if opcion == "0":
            print("Saliendo del sistema...")
            break
        elif opcion == "1":
            registrar_libro(catalogo_libros)
        elif opcion == "2":
            cargar_catalogo_demo(catalogo_libros)
        elif opcion == "3":
            registrar_venta(catalogo_libros)
        elif opcion == "4":
            generar_reporte(catalogo_libros)
        elif opcion == "5":
            buscar_libro_texto(catalogo_libros)
        else:
            print("Opción no válida. Intenta de nuevo.")


if __name__ == "__main__":
    ejecutar_sistema()