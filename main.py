"""
Bayron Alejandro Ramirez Vargas
Grupo: 213022
Problema 2: Un restaurante gestiona su menú mediante una matriz con el siguiente formato:
[Nombre del producto, Categoría, Precio base]
Se requiere implementar una funcionalidad que aplique una promoción a ciertos productos del menú.
"""
def main():
    # Matriz con minimo 6 productos: [Nombre del producto, Categoría, Precio base]
    menu_restaurante = [
        ["Bandeja Paisa", "Platos Fuertes", 38000],
        ["Ajiaco Santafereño", "Platos Fuertes", 28000],
        ["Ceviche de Camarón", "Entradas", 24000],
        ["Patacones con Hogao", "Entradas", 14000],
        ["Churrasco Argentino", "Platos Fuertes", 45000],
        ["Jugo Natural", "Bebidas", 9500],
        ["Tiramisú", "Postres", 16000]
    ] #Listas anidadas

    # Parámetros de la lógica de negocio
    CATEGORIA_OBJETIVO = "Platos Fuertes"
    UMBRAL_PRECIO = 30000

    # Ejecución del reporte
    generar_reporte_menu(menu_restaurante, CATEGORIA_OBJETIVO, UMBRAL_PRECIO)

def generar_reporte_menu(menu, categoria_objetivo, umbral_precio):
    """
    Recorre la matriz del menú y muestra el nombre, precio base y precio final
    de cada producto.
    """
    print("=" * 65)
    print(f"REPORTE DE PROMOCIÓN DEL MENÚ")
    print(f"Condición: Categoría '{categoria_objetivo}' y Precio > ${umbral_precio:,.0f}")
    print("=" * 65)
    print(f"{'PRODUCTO':<25} | {'PRECIO BASE':<16} | {'PRECIO FINAL':<16}")
    print("-" * 65)

    for producto in menu:
        nombre = producto[0]
        categoria = producto[1]
        precio_base = producto[2]

        precio_final = calcular_precio_final(
            categoria, precio_base, categoria_objetivo, umbral_precio
        )

        print(f"{nombre:<25} | ${precio_base:>14,.2f} | ${precio_final:>14,.2f}")

    print("=" * 65)

def calcular_precio_final(categoria, precio_base, categoria_objetivo, umbral_precio):
    """
    Calcula el precio final de un producto aplicando un 15% de descuento
    si pertenece a la categoría objetivo y su precio base supera el umbral.
    """
    if categoria == categoria_objetivo and precio_base > umbral_precio:
        descuento = precio_base * 0.15
        precio_final = precio_base - descuento
    else:
        precio_final = precio_base

    return precio_final

if __name__ == "__main__":
    main()