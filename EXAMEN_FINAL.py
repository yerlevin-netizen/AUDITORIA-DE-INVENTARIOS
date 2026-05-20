# JESUS YERLEVIN RODRIGUEZ CELIS
# GRUPO 213022_111
# INGENIERIA EN TLECOMUNICACIONES 
# AUTORIA PROPIA 

# AUDITORIA DE INVENTARIOS

print("***AUDITORIA DE INVENTARIOS Y REABASTECIMIENTO***")
#-----------------------
# DATOS DEL INVENTARIO 
# ARTICULOS DE LA MATRIZ
inventario= [["A01","fibra optica",100,500],
             ["A02","cable RJ45",200,500],
             ["A03","routers",25,100],
             ["A04","tarjetas de red",20,100],
             ["A05","switches",45,100]]

#-----------------------
# FUNCION PARA MOSTRAR EL INVENTARIO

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