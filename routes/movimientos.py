from flask import Blueprint, request, jsonify
from services.services import ingresos, salida, transferencia, obtener_stock

movimientos_bp = Blueprint('movimientos', __name__)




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

     
  
       