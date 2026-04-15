
#Parte 1 crear lista de diccionarios editada
ventas = [
    {"fecha": "2024-01-01", "producto": "Laptop", "cantidad": 2, "precio": 1200},
    {"fecha": "2024-01-02", "producto": "Mouse", "cantidad": 5, "precio": 500},
    {"fecha": "2024-01-03", "producto": "Estuche", "cantidad": 1, "precio": 6500},
    {"fecha": "2024-01-04", "producto": "Teclado", "cantidad": 3, "precio": 3500},
    {"fecha": "2024-01-05", "producto": "Tablet", "cantidad": 2, "precio": 1200},
]


# 2 Calculo de Ingresos totales
ingresos_totales = 0 #Inicio de la variable
for venta in ventas: #aquí se recorre la cadena dentro de ventas
    ingresos_totales += venta["cantidad"] * venta["precio"] #Se calcula el ingreso de esa venta multiplicando la cantidad de prodcutos vendidos por el precio unitario
    #Se suma el valor al total acumulado 
    print("Ingresos Totales:", ingresos_totales)


# 3 Análisis del producto mas vendido 
ventas_por_producto = {} #nuevo diccionario
for venta in ventas: #recorre cada venta dentro de la lista "ventas"
    producto = venta["producto"] #se busca el nombre del producto de la venta actual
    ventas_por_producto[producto] = ventas_por_producto.get(producto, 0) + venta["cantidad"] 
    #el método.get() según invesgigue es un patron para obtener el valro de un atributo de un objeto
producto_mas_vendido = max(ventas_por_producto, key=ventas_por_producto.get)
print("Producto más vendido:", producto_mas_vendido)
#producto mas vendido usando max(), ya que este obtiene el elemento con el valor mas altode un diccionario


#4 Promedio de precio pr prodcuto
precios_por_producto = {} #Nunevo diccionario, que guardara nfo de prexcios por producto
for venta in ventas: #recorre cada venta en la listad de "ventas"
    producto = venta["producto"] #se busca el nombre del producto
    ingresos = venta["cantidad"] * venta["precio"] #se calcula el ingreso de esa venta multiplicando 
    if producto not in precios_por_producto:
        precios_por_producto[producto] = (ingresos, venta["cantidad"])# incia la tupla con valores de la primera ventaa de ese prodcuto
    else: #se usa para actualizar la tupla sumando los ingresos y cantidades pero solo cuando ya existe
        suma_ingresos, suma_cantidades = precios_por_producto[producto]
        precios_por_producto[producto] = (suma_ingresos + ingresos, suma_cantidades + venta["cantidad"])
    precios_promedio = {p: ingresos/cant for p, (ingresos, cant) in precios_por_producto.items()} # diccionario para el precio promedio promedio por producto
print("Precios promedio:", precios_promedio)


# 5 Ventas por día
ingresos_por_dia = {} #nuevo diccionario
for venta in ventas:
    fecha = venta["fecha"] #las fechas son las claves
    ingresos = venta["cantidad"] * venta["precio"] #estos son los valores total generados en cada dia
    ingresos_por_dia[fecha] = ingresos_por_dia.get(fecha, 0) + ingresos 
    #ingreso acumulado de esa fecha
print("Ingresos por día:", ingresos_por_dia)

# 6 representación de datos
resumen_ventas = {} #nuevo diccionario
for producto in ventas_por_producto:
    cantidad_total = ventas_por_producto[producto] #obtenemos la canatidad total vendida de ese producto
    ingresos_totales_producto, _ = precios_por_producto[producto] #se recupera los ingresos totales generados por ese propducto desde "precios por producto"
    precio_promedio = precios_promedio[producto]

    resumen_ventas[producto] = { #nuevo diccionario anidado
        "cantidad_total": cantidad_total, #numero de unidades vendidas
        "ingresos_totales": ingresos_totales_producto, #dinero generado por ese producto
        "precio_promedio": precio_promedio #promedio del precio de venta
    }

print("Resumen de ventas:", resumen_ventas) 


