from datos import cargar

ARCHIVO = "precios_juarez.csv"
filas = cargar(ARCHIVO)

nombre_app = "Comparador de precios en Ciudad Juárez"
descripcion_app = "Una herramienta para comparar precios y ahorrar en las compras de la canasta básica."
persona = "Mariana, madre de familia"
quien_es = "Vive en Ciudad Juárez y busca aprovechar mejor su presupuesto familiar."
decision = "Elegir dónde comprar y conocer qué productos han aumentado de precio."

# Funciones auxiliares

def unicos(registros, columna):
    opciones = []
    for fila in registros:
        if fila[columna] not in opciones:
            opciones.append(fila[columna])
    return opciones


def promedio(valores):
    total = 0
    for valor in valores:
        total = total + valor
    return total / len(valores)


# PREGUNTA 1
pregunta_1 = "¿Qué cadena de supermercados tiene los precios más económicos en los productos de la canasta básica?"

supermercados = []
for fila in filas:
    if fila["canasta_basica"] == "Sí" and fila["tipo_tienda"] == "Supermercado" and fila["precio_2026"] is not None:
        supermercados.append(fila)

opciones_grafica_1 = unicos(supermercados, "cadena")
productos_comunes = []
for producto in unicos(supermercados, "id_producto"):
    cadenas_producto = []
    for fila in supermercados:
        if fila["id_producto"] == producto and fila["cadena"] not in cadenas_producto:
            cadenas_producto.append(fila["cadena"])
    if len(cadenas_producto) == len(opciones_grafica_1):
        productos_comunes.append(producto)


def costo_canasta(cadena):
    total = 0
    for producto in productos_comunes:
        precios = []
        for fila in supermercados:
            if fila["cadena"] == cadena and fila["id_producto"] == producto:
                precios.append(fila["precio_2026"])
        total = total + promedio(precios)
    return round(total, 2)


def calcular_valores_grafica_1(opciones):
    valores = []
    for opcion in opciones:
        valores.append(costo_canasta(opcion))
    return valores


def calcular_respuesta_1():
    mejor = opciones_grafica_1[0]
    for cadena in opciones_grafica_1:
        if costo_canasta(cadena) < costo_canasta(mejor):
            mejor = cadena
    return f"{mejor}: ${costo_canasta(mejor):.2f} MXN por {len(productos_comunes)} productos comparables."

respuesta_1 = calcular_respuesta_1()
titulo_grafica_1 = "Costo de los mismos productos de la canasta básica en 2026 (MXN)"
valores_grafica_1 = calcular_valores_grafica_1(opciones_grafica_1)
pasos_1 = [
    "Se seleccionaron los productos de la canasta básica vendidos en supermercados con precio de 2026.",
    f"Se identificaron {len(productos_comunes)} productos con el mismo identificador disponibles en todas las cadenas.",
    "Se calculó el precio promedio de cada producto por cadena y se sumaron esos precios.",
    "Se eligió la cadena con el menor costo de la canasta comparable."
]

# Registros con precios comparables de ambos años
comparables = []
for fila in filas:
    if fila["precio_2025"] is not None and fila["precio_2026"] is not None:
        if fila["precio_2025"] > 0:
            comparables.append(fila)

# PREGUNTA 2
pregunta_2 = "¿Qué categoría de productos presentó el mayor incremento porcentual de precios entre 2025 y 2026?"


def aumento_categoria(categoria):
    cambios = []
    for fila in comparables:
        if fila["categoria"] == categoria:
            cambio = (fila["precio_2026"] - fila["precio_2025"]) / fila["precio_2025"] * 100
            cambios.append(cambio)
    return round(promedio(cambios), 2)

# Seleccionar las cinco categorías con mayor variación usando ciclos.
def mayores(opciones, funcion, cantidad):
    pendientes = opciones[:]
    resultado = []
    while len(pendientes) > 0 and len(resultado) < cantidad:
        mejor = pendientes[0]
        for opcion in pendientes:
            if funcion(opcion) > funcion(mejor):
                mejor = opcion
        resultado.append(mejor)
        pendientes.remove(mejor)
    return resultado

opciones_grafica_2 = mayores(unicos(comparables, "categoria"), aumento_categoria, 5)


def calcular_respuesta_2():
    mejor = opciones_grafica_2[0]
    return f"{mejor}: {aumento_categoria(mejor):.2f}% de variación promedio."


def calcular_valores_grafica_2(opciones):
    valores = []
    for opcion in opciones:
        valores.append(aumento_categoria(opcion))
    return valores

respuesta_2 = calcular_respuesta_2()
titulo_grafica_2 = "Cinco categorías con mayor variación promedio de precios (%)"
valores_grafica_2 = calcular_valores_grafica_2(opciones_grafica_2)
pasos_2 = [
    "Se seleccionaron los registros con precios válidos de 2025 y 2026.",
    "Se calculó la variación porcentual de cada registro: (precio 2026 - precio 2025) / precio 2025 × 100.",
    "Se obtuvo el promedio de las variaciones de cada categoría.",
    "Se identificaron las cinco categorías con mayor variación y se seleccionó la primera."
]

# PREGUNTA 3
pregunta_3 = "¿Qué productos de la canasta básica registraron el mayor aumento de precio entre 2025 y 2026?"
canasta = []
for fila in comparables:
    if fila["canasta_basica"] == "Sí":
        canasta.append(fila)


def aumento_producto(producto):
    cambios = []
    for fila in canasta:
        if fila["tipo_producto"] == producto:
            cambios.append(fila["precio_2026"] - fila["precio_2025"])
    return round(promedio(cambios), 2)

opciones_grafica_3 = mayores(unicos(canasta, "tipo_producto"), aumento_producto, 5)


def calcular_respuesta_3():
    texto = ""
    for producto in opciones_grafica_3[:3]:
        if texto != "":
            texto = texto + "; "
        texto = texto + f"{producto}: ${aumento_producto(producto):.2f}"
    return texto + " MXN de aumento promedio."


def calcular_valores_grafica_3(opciones):
    valores = []
    for opcion in opciones:
        valores.append(aumento_producto(opcion))
    return valores

respuesta_3 = calcular_respuesta_3()
titulo_grafica_3 = "Cinco productos básicos con mayor aumento promedio (MXN)"
valores_grafica_3 = calcular_valores_grafica_3(opciones_grafica_3)
pasos_3 = [
    "Se seleccionaron los productos de la canasta básica con precios válidos en ambos años.",
    "Se restó el precio de 2025 al precio de 2026 en cada registro.",
    "Se calculó el aumento promedio en pesos por tipo de producto.",
    "Se identificaron los cinco mayores aumentos y se destacaron los tres primeros."
]
