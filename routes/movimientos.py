from flask import Blueprint, request, jsonify
from services.services import ingresos, salida, transferencia, obtener_stock
from models.tablas import Bodega, Producto, Ubicacion

movimientos_bp = Blueprint('movimientos', __name__)


@movimientos_bp.route('/bodegas', methods=['GET'])
def listar_bodegas():
    bodegas = Bodega.query.all()
    return jsonify([{'id_bodega': b.id_bodega, 'nombre': b.nombre, 'tipo': b.tipo} for b in bodegas]), 200


@movimientos_bp.route('/productos', methods=['GET'])
def listar_productos():
    productos = Producto.query.all()
    return jsonify([{'id_producto': p.id_producto, 'nombre': p.nombre, 'sku': p.sku} for p in productos]), 200


@movimientos_bp.route('/ubicaciones', methods=['GET'])
def listar_ubicaciones():
    id_bodega = request.args.get('id_bodega')
    query = Ubicacion.query
    if id_bodega:
        query = query.filter_by(id_bodega=int(id_bodega))
    ubicaciones = query.all()
    return jsonify([{
        'id_ubicacion': u.id_ubicacion,
        'codigo': u.codigo,
        'descripcion': u.descripcion,
        'id_bodega': u.id_bodega
    } for u in ubicaciones]), 200




@movimientos_bp.route('/entradas', methods=['POST'])
def crear_ingreso():
    data= request.get_json()
    # Aquí puedes procesar los datos recibidos y realizar las operaciones necesarias

    id_bodega    = data.get("id_bodega")
    id_ubicacion = data.get("id_ubicacion")
    id_producto  = data.get("id_producto")
    cantidad     = data.get("cantidad")
    comentario   = data.get("comentario")

    try:
        resultado = ingresos(id_bodega=id_bodega, 
                            id_ubicacion=id_ubicacion,
                            id_producto=id_producto, 
                            cantidad=cantidad, 
                            comentario=comentario)
        return jsonify({"message": "Ingreso creado exitosamente", "id_movimiento": resultado[0].id_movimiento}), 201
    
    except ValueError as e:
        return jsonify({"error": str(e)}), 400  
    except Exception as e:
        return jsonify({"error": "Error interno del servidor"}), 500
    
@movimientos_bp.route('/salidas', methods=['POST'])
def crear_salida():
    data= request.get_json()
    # Aquí puedes procesar los datos recibidos y realizar las operaciones necesarias

    id_bodega=data.get("id_bodega")
    id_ubicacion=data.get("id_ubicacion")
    id_producto=data.get("id_producto")
    cantidad=data.get("cantidad")
    comentario=data.get("comentario")

    try:
        resultado = salida(id_bodega=id_bodega, 
                            id_ubicacion=id_ubicacion,
                            id_producto=id_producto, 
                            cantidad=cantidad, 
                            comentario=comentario)
        return jsonify({"message": "Salida creada exitosamente", "id_movimiento": resultado[0].id_movimiento}), 201
    
    except ValueError as e:
        return jsonify({"error": str(e)}), 400  
    except Exception as e:
        return jsonify({"error": "Error interno del servidor"}), 500
    


@movimientos_bp.route('/transferencia', methods=['POST'])
def crear_transferencia():
    data= request.get_json()

    id_ubicacion_origen=data.get("id_ubicacion_origen")
    id_ubicacion_destino=data.get("id_ubicacion_destino")
    id_producto=data.get("id_producto")
    cantidad=data.get('cantidad')
    comentario=data.get('comentario')

    try:
        resultado = transferencia(cantidad=cantidad,
                                  id_producto=id_producto,
                                  id_ubicacion_origen=id_ubicacion_origen,
                                  id_ubicacion_destino=id_ubicacion_destino,
                                  comentario=comentario)
        return jsonify({"message": "Transferencia creada exitosamente", "id_movimiento": resultado[0].id_movimiento}), 201

    except ValueError as e:
        return jsonify({"error": str(e)}), 400
    except Exception as e:
        return jsonify({"error": "Error interno del servidor"}), 500
    

@movimientos_bp.route('/stock', methods=['GET'])
def obtener_stock_endpoint():
    id_producto = request.args.get('id_producto')
    id_ubicacion = request.args.get('id_ubicacion')

    try:
        resultado = obtener_stock(id_producto=id_producto, id_ubicacion=id_ubicacion)
        
        return jsonify(resultado), 200

    except ValueError as e:
        return jsonify({"error": str(e)}), 400
    except Exception as e:
        return jsonify({"error": "Error interno del servidor"}), 500

     
  
       