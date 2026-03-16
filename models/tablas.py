from utils.db import db

class Estacion(db.Model):
    __tablename__ = 'estacion'

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)    
    nombre = db.Column(db.String(255), nullable=False, unique=True)



class Bodega(db.Model):
    __tablename__ = 'bodega'

    id_bodega = db.Column(db.Integer, primary_key=True, autoincrement=True)    
    nombre = db.Column(db.String(255), nullable=False, unique=True)
    tipo = db.Column(db.Enum('bodega', 'tienda', name='tienda_bodega'), nullable=False)
    direccion = db.Column(db.String(255), nullable=True)

class Ubicacion(db.Model):
    __tablename__ = 'ubicacion'

    id_ubicacion = db.Column(db.Integer, primary_key=True, autoincrement=True)    
    codigo = db.Column(db.String(255), nullable=False, unique=False)
    descripcion = db.Column(db.String(255), nullable=True)
    id_bodega = db.Column(db.Integer, db.ForeignKey('bodega.id_bodega'), nullable=False)
    id_estacion = db.Column(db.Integer, db.ForeignKey('estacion.id'), nullable=False)

class Producto(db.Model):
    __tablename__ = 'producto'

    id_producto = db.Column(db.Integer, primary_key=True, autoincrement=True)    
    nombre = db.Column(db.String(255), nullable=False, unique=True)
    sku = db.Column(db.String(255), nullable=False, unique=True)
    id_estacion = db.Column(db.Integer, db.ForeignKey('estacion.id'), nullable=False)

class movimiento(db.Model):
    __tablename__ = 'movimiento'

    id_movimiento = db.Column(db.Integer, primary_key=True, autoincrement=True)    
    fecha = db.Column(db.DateTime(timezone=True), server_default=db.func.now(), nullable=False)
    tipo= db.Column(db.String(255), nullable=False)
    comentario = db.Column(db.String(255), nullable=True)
    destino_bodega_id= db.Column(db.Integer, db.ForeignKey('bodega.id_bodega'), nullable=True)


class DetalleMovimiento(db.Model):
    __tablename__ = 'detalle_movimiento'

    id_detalle_movimiento = db.Column(db.Integer, primary_key=True, autoincrement=True)    
    id_movimiento = db.Column(db.Integer, db.ForeignKey('movimiento.id_movimiento'), nullable=False)
    id_producto = db.Column(db.Integer, db.ForeignKey('producto.id_producto'), nullable=False)
    cantidad = db.Column(db.Integer, nullable=False)
    id_ubicacion_origen= db.Column(db.Integer, db.ForeignKey('ubicacion.id_ubicacion'), nullable=False)
    id_ubicacion_destino= db.Column(db.Integer, db.ForeignKey('ubicacion.id_ubicacion'), nullable=False)

class Stock(db.Model):
    __tablename__ = 'stock'

    id_stock = db.Column(db.Integer, primary_key=True, autoincrement=True)    
    id_producto = db.Column(db.Integer, db.ForeignKey('producto.id_producto'), nullable=False)
    id_ubicacion = db.Column(db.Integer, db.ForeignKey('ubicacion.id_ubicacion'), nullable=False)
    cantidad = db.Column(db.Integer, nullable=False)