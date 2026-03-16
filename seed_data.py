from app import app
from utils.db import db
from models.tablas import Estacion, Bodega, Ubicacion, Producto

def estacion_seed():
    estaciones=["verano","invierno","primavera","otoño"]
    with app.app_context():
       
        for nombre in estaciones:
        
            estacion = Estacion.query.filter_by(nombre=nombre).first()
            if not estacion:
                estacion = Estacion(nombre=nombre)
            
            db.session.add(estacion)

        db.session.commit()



def bodega_seed():
    bodega=[
        {"nombre":"bodega central",
         "tipo":"bodega",
         "direccion":"macul"},
        
        
        {"nombre":"tienda maipu", 
         "tipo":"tienda", 
         "direccion":"maipu"},


        {"nombre":"tienda providencia", 
         "tipo":"tienda", 
         "direccion":"providencia"}
    ]

    with app.app_context():

        for b in bodega:
            bodega = Bodega.query.filter_by(nombre=b["nombre"]).first()
            if not bodega:
                nueva = Bodega(nombre=b["nombre"], 
                               tipo=b["tipo"], 
                               direccion=b["direccion"])
               
               
                db.session.add(nueva)
        db.session.commit()


def ubicacion_seed():
    with app.app_context():
    
        bodega_central = Bodega.query.filter_by(nombre="bodega central").first()
        tienda_maipu = Bodega.query.filter_by(nombre="tienda maipu").first()
        tienda_providencia = Bodega.query.filter_by(nombre="tienda providencia").first()

        data=Estacion.query.all()
        estaciones_por_nombre = {e.nombre: e for e in data}      

        definicion=[]

        for nombre_est in ["primavera","verano","invierno","otoño"]:
            est= estaciones_por_nombre[nombre_est]
            definicion.append({
                "id_bodega": bodega_central.id_bodega, 
                "id_estacion": est.id, 
                "codigo": f"{nombre_est.upper()}"})


        for nombre_est in ["primavera","verano","invierno","otoño"]:
            est= estaciones_por_nombre.get(nombre_est)
            definicion.append({
                "id_bodega": tienda_maipu.id_bodega, 
                "id_estacion": est.id, 
                "codigo": f"{nombre_est.upper()}"})

        for nombre_est in ["primavera","verano","invierno","otoño"]:
            est= estaciones_por_nombre.get(nombre_est)
            definicion.append(
                {"id_bodega": tienda_providencia.id_bodega, 
                "id_estacion": est.id, 
                "codigo": f"{nombre_est.upper()}"})
                            
                               

        for data in definicion:
            existe=Ubicacion.query.filter_by(id_bodega=data["id_bodega"],
                                              id_estacion=data["id_estacion"]).first()
            
            
            
            if not existe:
                nueva=Ubicacion(id_bodega=data["id_bodega"], 
                                id_estacion=data["id_estacion"], 
                                codigo=data["codigo"], 
                                descripcion=f"Ubicacion para {data['id_bodega']} en {data['id_estacion']}")
                
                db.session.add(nueva)

        db.session.commit()


def producto_seed():
    with app.app_context():
        
        estacion= Estacion.query.all()
        estaciones_por_nombre={e.nombre: e for e in estacion}

        productos_por_estacion={
            "verano":[
                {"nombre":"poloblue", "sku":"PB001"},
                {"nombre":"megara", "sku":"MG001"},
                {"nombre":"issey miyake", "sku":"IM001"}
            ],

        

            "primavera":[
                {"nombre":"the dreamer", "sku":"TD001"},
                {"nombre":"l'eau d'issey", "sku":"LEI001"},
                {"nombre":"issey miyake intense", "sku":"IMI001"}

            ],
            

            "invierno":[
                {"nombre":"asad", "sku":"AS001"},
                {"nombre":"bottled night", "sku":"BN001"},
                {"nombre":"eros flame", "sku":"EFF001"}
            ],


            "otoño":[
                {"nombre":"l'eau d'issey pour homme", "sku":"LEIPH001"},
                {"nombre":"l'eau d'issey pour femme", "sku":"LEIPF001"},
                {"nombre":"l'eau d'issey pure", "sku":"LEIPP001"}
            ]
}


        definicion=[]


        for nombre_est, productos in productos_por_estacion.items():
                est=estaciones_por_nombre[nombre_est]

                for p in productos: 
                    definicion.append({
                        "nombre": p["nombre"],
                        "sku": p["sku"],
                        "id_estacion": est.id
                    })

        for data in definicion:
            existe=Producto.query.filter_by(nombre=data["nombre"], sku=data["sku"]).first()

            if not existe:
                nuevo=Producto(nombre=data["nombre"], 
                                sku=data["sku"], 
                                id_estacion=data["id_estacion"])
                db.session.add(nuevo)

        db.session.commit()


                












if __name__ == "__main__":
    estacion_seed()
    bodega_seed()
    ubicacion_seed()
    producto_seed()