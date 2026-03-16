# Warehouse Management System

API REST para gestión de inventario de bodegas y tiendas, desarrollada con Flask y MySQL. Permite registrar ingresos, salidas y transferencias de productos entre ubicaciones, con consultas de stock en tiempo real.

---

## Tecnologias

- **Backend**: Python 3.13 + Flask 3.1
- **Base de datos**: MySQL con SQLAlchemy 2.0
- **Driver**: PyMySQL
- **Validacion**: Pydantic 2
- **Variables de entorno**: python-dotenv

---

## Estructura del proyecto

```
warehouse/
├── app.py                  # Punto de entrada, registro de blueprints
├── seed_data.py            # Script para poblar la base de datos
├── requirements.txt        # Dependencias Python
├── .env                    # Variables de entorno (no se sube al repo)
├── config/
│   └── config.py           # Configuracion por entorno
├── models/
│   └── tablas.py           # Modelos SQLAlchemy (tablas)
├── routes/
│   └── movimientos.py      # Endpoints de la API
├── services/
│   └── services.py         # Logica de negocio
└── utils/
    └── db.py               # Inicializacion de SQLAlchemy
```

---

## Modelo de datos

```
Estacion ──┬── Ubicacion ──── Bodega
           └── Producto
                  │
           DetalleMovimiento ──── Movimiento
                  │
                Stock
```

| Tabla               | Descripcion                                      |
|---------------------|--------------------------------------------------|
| `Estacion`          | Temporadas: verano, invierno, primavera, otono   |
| `Bodega`            | Bodegas y tiendas fisicas                        |
| `Ubicacion`         | Espacios dentro de cada bodega, por temporada    |
| `Producto`          | Productos con SKU y temporada asignada           |
| `Movimiento`        | Registro de cada operacion (ingreso/salida/transferencia) |
| `DetalleMovimiento` | Lineas de detalle por producto en cada movimiento|
| `Stock`             | Cantidad actual de cada producto por ubicacion   |

---

## Instalacion

### Requisitos previos

- Python 3.10+
- MySQL corriendo en `localhost:3306`
- Base de datos `inventario` creada

### Pasos

```bash
# 1. Clonar el repositorio
git clone <url-del-repo>
cd warehouse

# 2. Crear y activar entorno virtual
python -m venv venv
source venv/bin/activate        # Linux/Mac
venv\Scripts\activate           # Windows

# 3. Instalar dependencias
pip install -r requirements.txt

# 4. Crear archivo .env con las credenciales
```

Contenido del `.env`:

```env
DB_USER=root
DB_PASSWORD=tu_password
DB_HOST=localhost
DB_PORT=3306
DB_NAME=inventario
```

```bash
# 5. Crear las tablas y poblar datos de ejemplo
python seed_data.py

# 6. Ejecutar la aplicacion
python app.py
```

El servidor corre en `http://localhost:5000`.

---

## Endpoints

### Health check

| Metodo | Ruta    | Descripcion       |
|--------|---------|-------------------|
| GET    | `/`     | Estado del server |
| GET    | `/test` | Endpoint de prueba|

---

### Movimientos (`/movimientos`)

#### POST `/movimientos/entradas` — Ingreso de productos

Registra la entrada de productos a una ubicacion de bodega.

**Body:**
```json
{
  "id_bodega": 1,
  "id_ubicacion": 2,
  "id_producto": 3,
  "cantidad": 50,
  "comentario": "Ingreso inicial temporada verano"
}
```

**Respuesta exitosa:**
```json
{
  "message": "Ingreso creado exitosamente",
  "id_movimiento": 1
}
```

---

#### POST `/movimientos/salidas` — Salida de productos

Registra la salida de productos de una ubicacion.

**Body:**
```json
{
  "id_ubicacion": 2,
  "id_producto": 3,
  "cantidad": 10,
  "comentario": "Despacho a cliente"
}
```

**Respuesta exitosa:**
```json
{
  "message": "Salida creada exitosamente",
  "id_movimiento": 5
}
```

---

#### POST `/movimientos/transferencia` — Transferencia entre ubicaciones

Mueve stock de una ubicacion a otra (pueden ser bodegas distintas).

**Body:**
```json
{
  "id_producto": 3,
  "id_ubicacion_origen": 2,
  "id_ubicacion_destino": 6,
  "destino_bodega_id": 2,
  "cantidad": 20,
  "comentario": "Reposicion tienda Maipu"
}
```

**Respuesta exitosa:**
```json
{
  "message": "Transferencia creada exitosamente",
  "id_movimiento": 8
}
```

---

#### GET `/movimientos/stock` — Consulta de stock

Devuelve el inventario actual. Soporta filtros opcionales por producto y/o ubicacion.

**Query params (opcionales):**
- `id_producto` — filtra por producto
- `id_ubicacion` — filtra por ubicacion

**Ejemplo:** `/movimientos/stock?id_producto=1`

**Respuesta:**
```json
[
  {
    "id_producto": 1,
    "nombre_producto": "poloblue",
    "id_ubicacion": 1,
    "nombre_ubicacion": "VERANO",
    "id_bodega": 1,
    "nombre_bodega": "bodega central",
    "cantidad": 40
  }
]
```

---

## Datos de ejemplo (seed)

El script `seed_data.py` carga:

- **4 temporadas**: verano, invierno, primavera, otono
- **3 bodegas/tiendas**:
  - Bodega Central (Macul)
  - Tienda Maipu
  - Tienda Providencia
- **12 ubicaciones** (una por temporada en cada bodega)
- **12 productos** (perfumes organizados por temporada):
  - Verano: Poloblue, Megara, Issey Miyake
  - Primavera: The Dreamer, L'eau d'Issey, Issey Miyake Intense
  - Invierno: Asad, Bottled Night, Eros Flame
  - Otono: L'eau d'Issey Pour Homme, L'eau d'Issey Pour Femme, L'eau d'Issey Pure

---

## Validaciones

El sistema valida automaticamente:

- La ubicacion pertenece a la bodega indicada
- El producto existe en el sistema
- La cantidad es mayor a cero
- Hay suficiente stock antes de realizar salidas o transferencias
- El origen y destino son distintos en transferencias

Los errores retornan HTTP `400` con un mensaje descriptivo.

---

## Errores comunes

| Codigo | Causa                                      |
|--------|--------------------------------------------|
| 400    | Datos invalidos o stock insuficiente       |
| 404    | Recurso no encontrado                      |
| 500    | Error interno del servidor                 |
