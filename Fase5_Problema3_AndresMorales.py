# Nombre del estudiante: Andres Steveen Morales Riveros
# Grupo: 213022_875
# Programa: Ingeniería de Sistemas
# Código Fuente: autoría propia

#Matriz de inventario con los siguientes campos: código, nombre del producto, stock actual y stock mínimo
inventario = [
    ["001", "Teclado inalámbrico", 25, 10],
    ["002", "Mouse ergonómico", 8, 15],
    ["003", "Monitor LED", 12, 5],
    ["004", "Cable HDMI", 20, 20],
    ["005", "Disco duro", 4, 8]
]

#calcular la cantidad a pedir para cada producto en el inventario
def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    """Calcula las unidades necesarias para alcanzar el stock mínimo."""
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0

# Mostrar los resultados
ancho_tabla = 86
print("=" * ancho_tabla)
print("REPORTE DE INVENTARIO".center(ancho_tabla))
print("=" * ancho_tabla)
print(
    f"{'Código':<10}{'Producto':<26}{'Stock actual':>15}"
    f"{'Stock mínimo':>15}{'Cantidad a pedir':>20}"
)
print("-" * ancho_tabla)

for codigo, nombre, stock_actual, stock_minimo in inventario:
    pedir = calcular_cantidad_a_pedir(stock_actual, stock_minimo)
    print(
        f"{codigo:<10}{nombre:<26}{stock_actual:>15}"
        f"{stock_minimo:>15}{pedir:>20}"
    )

print("=" * ancho_tabla)

