# JESUS YERLEVIN RODRIGUEZ CELIS
# GRUPO 213022_111
# INGENIERIA EN TLECOMUNICACIONES 
# AUTORIA PROPIA 

# AUDITORIA DE INVENTARIOS


#-----------------------
# DATOS DEFINIDOS DEL INVENTARIO 
# ARTICULOS DE LA MATRIZ
productos_base= [["A01","fibra optica",500],
                ["A02","cable RJ45",500],
                ["A03","routers",100],
                ["A04","tarjetas de red",100],
                ["A05","switches",100]]
inventario=[]

print("***AUDITORIA DE INVENTARIOS Y REABASTECIMIENTO***")
print("\n--por favor ingrese los datos del stock actual:")

# utilizamos un bucle for para recorrer cada producto en la lista

for producto in productos_base:
    codigo= producto[0]
    descripcion= producto[1]
    stock_minimo= producto[2]

    # Utilizamos un bucle infinito para que se rompa solo cuando el usuario ingrese numeros validos
    while True:
        try:
            stock_actual= int(input(f"Ingrese el stock actual de {descripcion} (codigo {codigo}): "))

            if stock_actual < 0:
                print("El stock actual no puede ser negativo. Por favor, ingrese un valor válido.")
                continue #regresa al inicio del bucle para pedir el dato nuevamente
            break # rompe el bucle si el dato es valido y continua con el siguiente producto
        except ValueError:
            print("Por favor, ingrese un número válido.")

    # armamos la fila completa con las 4 columnas: codigo, descripcion, stock actual y stock minimo
    fila_producto= [codigo, descripcion, stock_actual, stock_minimo]

    # Agregamos la fila completa a la matriz de inventario utilizando el método append.
    inventario.append(fila_producto)

#-----------------------
# FUNCION PARA CALCULAR LA CANTIDAD A PEDIR PARA REABASTECIMIENTO

def calcular_pedido(stock_actual, stock_minimo):
    # regla 1: si stock actual es menor al minimo requerido
    if stock_actual< stock_minimo:
        return stock_minimo-stock_actual # devuelve la diferencia
    
    # regla 2: si stock actual es mayor o igual al minimo requerido
    else:
        return 0 # no se necesita hacer un pedido
    
#-----------------------------------------------
# RECORRIDO DE LA MATRIZ Y GENERACION DE INFORME
print("\n--Informe de pedidos de reabastecimiento--")
print("\n=========================================================")
print(f"{'Articulo':<20} {'Codigo':<10} {'Cantidad a Pedir':<20}")
print("\n=========================================================")

# Utilizamos un bucle for para recorrer cada articulo en el inventario y extraer los datos.
for articulo in inventario:
    codigo= articulo[0]
    descripcion= articulo[1]
    stock_actual= articulo[2]
    stock_minimo= articulo[3]

    # Calculamos la cantidad a pedir utilizando la función calcular_pedido
    cantidad_pedido= calcular_pedido(stock_actual, stock_minimo)

    # Imprimimos el informe para cada articulo
    print(f"{descripcion:<20} {codigo:<10} {cantidad_pedido:<20}")

print("==========================================================")
print("\n--fin del informe--")

