

from models.tablas import Producto, Bodega, Stock, movimiento, DetalleMovimiento, Estacion, Ubicacion
from utils.db import db
from datetime import datetime


def ingresos(id_bodega, id_ubicacion, id_producto, cantidad, comentario=None):
   
   #leer tabla Ubicacion para validar que exista la ubicación
    ubicacion = Ubicacion.query.get(id_ubicacion)
    if not ubicacion:
        raise ValueError("Ubicación no encontrada")
    
    #leer tabla bodega para validar que exista la bodega
    bodega = Bodega.query.get(id_bodega)
    if not bodega:
        raise ValueError("Bodega no encontrada")
    
    if bodega.id_bodega != ubicacion.id_bodega:
        raise ValueError("La ubicación no pertenece a la bodega")
     

     #leer tabla producto para validar que exista el producto
    producto=Producto.query.get(id_producto)  
    if not producto:
         raise ValueError("Producto no encontrado")
    
    #verificar que la cantidad sea positiva
    if cantidad <= 0:
        raise ValueError("La cantidad debe ser un número positivo")
    
    #crear obejeto movimiento
    ahora = datetime.now()
    formateado = ahora.strftime("%Y-%m-%d %H:%M:%S")
    nuevo_movimiento = movimiento(fecha=formateado,
                                   tipo='ingreso', 
                                   comentario=comentario,
                                   destino_bodega_id=id_bodega)

    db.session.add(nuevo_movimiento)
    db.session.flush()


    #crear objeto detalle movimiento
    detalle_movimiento = DetalleMovimiento(id_movimiento=nuevo_movimiento.id_movimiento, 
                                           id_producto=id_producto, 
                                           cantidad=cantidad, 
                                           id_ubicacion_origen=id_ubicacion, 
                                           id_ubicacion_destino=id_ubicacion)
    
    db.session.add(detalle_movimiento)
    

    #actualizar stock

    nuevo_stock = Stock.query.filter_by(id_producto=id_producto, id_ubicacion=id_ubicacion).first()

    if not nuevo_stock:
        nuevo_stock = Stock(id_producto=id_producto, id_ubicacion=id_ubicacion, cantidad=0)
        db.session.add(nuevo_stock)

    nuevo_stock.cantidad += cantidad
    db.session.commit()

    return nuevo_movimiento, detalle_movimiento, nuevo_stock


def salida(id_bodega, id_ubicacion, id_producto, cantidad, comentario=None):
    
    ubicacion=Ubicacion.query.get(id_ubicacion)
    if not ubicacion:
        raise ValueError("Ubicación no encontrada")
    
    bodega=Bodega.query.get(id_bodega)
    if not bodega:
        raise ValueError("Bodega no encontrada")
    
    if bodega.id_bodega != ubicacion.id_bodega:
        raise ValueError("La ubicación no pertenece a la bodega")
    
    producto=Producto.query.get(id_producto)
    if not producto:
        raise ValueError("Producto no encontrado")
    

    if cantidad <= 0:
        raise ValueError("La cantidad debe ser un número positivo")
    
    stock= Stock.query.filter_by(id_producto=id_producto, id_ubicacion=id_ubicacion).first()
    if not stock or stock.cantidad < cantidad:
        raise ValueError("Stock insuficiente para realizar la salida")



    ahora = datetime.now()
    formateado = ahora.strftime("%Y-%m-%d %H:%M:%S")
    
    nuevo_movimiento = movimiento(fecha=formateado, 
                                  tipo='salida', 
                                  comentario=comentario, 
                                  destino_bodega_id=None)

    db.session.add(nuevo_movimiento)
    db.session.flush()



    detalle_movimiento = DetalleMovimiento(id_movimiento=nuevo_movimiento.id_movimiento, 
                                           id_producto=id_producto, 
                                           cantidad=cantidad, 
                                           id_ubicacion_origen=id_ubicacion, 
                                           id_ubicacion_destino=id_ubicacion)

    db.session.add(detalle_movimiento)
    
    stock.cantidad -= cantidad
    db.session.commit()
    return nuevo_movimiento, detalle_movimiento, stock


def transferencia(cantidad, id_producto, id_ubicacion_origen, id_ubicacion_destino, comentario=None):
    if cantidad <= 0:
        raise ValueError("La cantidad debe ser un número positivo")
   
    if id_ubicacion_origen == id_ubicacion_destino:
        raise ValueError("La ubicación de origen y destino no pueden ser la misma")


    ubicacion_origen = Ubicacion.query.get(id_ubicacion_origen)
    if not ubicacion_origen:
        raise ValueError("Ubicación de origen no encontrada")
    
    ubicacion_destino = Ubicacion.query.get(id_ubicacion_destino)
    if not ubicacion_destino:
        raise ValueError("Ubicación de destino no encontrada")
    
    
    bodega_origen = ubicacion_origen.id_bodega
    bodega_destino = ubicacion_destino.id_bodega

    producto = Producto.query.get(id_producto)
    if not producto:
        raise ValueError("Producto no encontrado")
    
    stock_origen= Stock.query.filter_by(id_producto=id_producto, id_ubicacion=id_ubicacion_origen).first()
    if not stock_origen or stock_origen.cantidad < cantidad:
        disponible = stock_origen.cantidad if stock_origen else 0
        raise ValueError(f"Stock insuficiente en la ubicación de origen. Disponible: {disponible}")
    
   
    ahora = datetime.now()
    formateado = ahora.strftime("%Y-%m-%d %H:%M:%S")
   
    nuevo_movimiento = movimiento(fecha=formateado, tipo='transferencia', 
                                  comentario=comentario, 
                                  destino_bodega_id=None)
    
    db.session.add(nuevo_movimiento)
    db.session.flush()

    detalle_movimiento = DetalleMovimiento(id_movimiento=nuevo_movimiento.id_movimiento, 
                                           id_producto=id_producto,
                                           cantidad=cantidad, 
                                           id_ubicacion_origen=id_ubicacion_origen, 
                                           id_ubicacion_destino=id_ubicacion_destino)

    db.session.add(detalle_movimiento)


    stock_origen.cantidad -= cantidad

    stock_destino = Stock.query.filter_by(id_producto=id_producto, id_ubicacion=id_ubicacion_destino).first()
    if not stock_destino:
        stock_destino = Stock(id_producto=id_producto,
                               id_ubicacion=id_ubicacion_destino, 
                              cantidad=0)
        db.session.add(stock_destino)
    stock_destino.cantidad += cantidad

    db.session.commit()
    return nuevo_movimiento, detalle_movimiento, stock_origen, stock_destino    


def obtener_stock(id_producto=None, id_ubicacion=None):
    query = db.session.query(
        Stock,
        Producto,
        Ubicacion,
        Bodega).join (Producto, Stock.id_producto == Producto.id_producto) \
        .join(Ubicacion, Stock.id_ubicacion == Ubicacion.id_ubicacion) \
        .join(Bodega, Ubicacion.id_bodega == Bodega.id_bodega)
    
    if id_producto:
        query = query.filter(Stock.id_producto == id_producto)
    if id_ubicacion:
        query = query.filter(Stock.id_ubicacion == id_ubicacion)
    
    resultado = query.all()

    stock_info = []
    for stock, producto, ubicacion, bodega in resultado:
        stock_info.append({
            'id_producto': producto.id_producto,
            'nombre_producto': producto.nombre,
            'id_ubicacion': ubicacion.id_ubicacion,
            'nombre_ubicacion': ubicacion.codigo,
            'id_bodega': bodega.id_bodega,
            'nombre_bodega': bodega.nombre,
            'cantidad': stock.cantidad
        })
    return stock_info