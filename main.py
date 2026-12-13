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

#for para recorrer la lista, y para evitar codigo repetidos 

def buscar_libro_por_codigo(catalogo, codigo):
    for libro in catalogo:
        if libro["codigo"].upper() == codigo.upper():
            return libro
    return None

# Función principal del sistema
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
            print("Opción en construcción...")

def registrar_libro(catalogo):
    print("\n--- NUEVO LIBRO ---")
    codigo = input("Código (ej. LIB01): ").strip().upper()
    if not codigo:
        codigo = f"LIB{len(catalogo) + 1:02d}"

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

    # Función para cargar datos de prueba

def cargar_catalogo_demo(catalogo):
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
            "codigo": cod, "titulo": tit, "autor": aut,
            "genero": gen, "formato": fmt, "precio": pre,
            "stock": stk, "vendidos": ven
        })
    print("Se cargaron 6 libros de prueba.")

# Función para clasificar el estado del stock
def clasificar_estado_stock(stock):
    if stock == 0:
        return "AGOTADO"
    elif stock <= UMBRAL_STOCK_BAJO:
        return "STOCK CRÍTICO"
    else:
        return "DISPONIBLE"

def registrar_venta(catalogo):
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

    if cantidad == 0 or cantidad > libro["stock"]:
        print("Cantidad inválida o stock insuficiente.")
        return

# Calcular subtotal, descuento y total con IVA
    subtotal = libro["precio"] * cantidad
    descuento = subtotal * DESCUENTO_VOLUMEN if cantidad >= CANTIDAD_MIN_DESCUENTO else 0.0
    total = (subtotal - descuento) * (1 + IVA)

    libro["stock"] -= cantidad
    libro["vendidos"] += cantidad

    print(f"\nSubtotal: ${subtotal:.2f} | Descuento: -${descuento:.2f} | Total con IVA: ${total:.2f}")
    print(f"Stock restante: {libro['stock']} ({clasificar_estado_stock(libro['stock'])})")

    if cantidad == 0:
        print("Operación cancelada.")
        return
    if cantidad > libro["stock"]:
        print(f"Stock insuficiente. Solo quedan {libro['stock']} unidades.")
        return

def generar_reporte(catalogo):
    if not catalogo:
        print("El catálogo está vacío.")
        return

    print("\n" + "-" * 75)
    print(f"{'CÓDIGO':<8} {'TÍTULO':<25} {'FORMATO':<10} {'STOCK':<7} {'ESTADO'}")
    print("-" * 75)

    for libro in catalogo:
        estado = clasificar_estado_stock(libro["stock"])
        print(f"{libro['codigo']:<8} {libro['titulo'][:24]:<25} {libro['formato']:<10} {libro['stock']:<7} {estado}")

    # Ordenar de más vendido a menos vendido
    catalogo_ordenado = sorted(catalogo, key=lambda x: x["vendidos"], reverse=True)

    for libro in catalogo_ordenado:
        estado = clasificar_estado_stock(libro["stock"])
        print(f"{libro['codigo']:<8} {libro['titulo'][:24]:<25} {libro['formato']:<10} {libro['stock']:<7} {estado}")
    
    # Estadísticas de ventas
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

    urgentes = [l["titulo"] for l in catalogo_ordenado if l["stock"] <= UMBRAL_STOCK_BAJO]
    if urgentes:
        print("Alertas de reposición:", ", ".join(urgentes))

def buscar_libro_texto(catalogo):
    termino = input("\nEscribe título o género a buscar: ").strip().lower()
    encontrados = [l for l in catalogo if termino in l["titulo"].lower() or termino in l["genero"].lower()]

    if not encontrados:
        print("No hubo coincidencias.")
        return

    for l in encontrados:
        print(f"[{l['codigo']}] {l['titulo']} - {l['genero']} (${l['precio']:.2f} | Stock: {l['stock']})")



if __name__ == "__main__":
    ejecutar_sistema()

    