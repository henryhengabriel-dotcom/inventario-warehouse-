from flask import Flask, redirect
from utils.db import db
from config.config import Config
from routes.movimientos import movimientos_bp
from flask_cors import CORS


app = Flask(__name__)


CORS(app)

app.config.from_object(Config)
app.register_blueprint(movimientos_bp, url_prefix='/movimientos')
db.init_app(app)      
@app.route('/')
def index():
    return redirect('/movimientos/bodegas')


with app.app_context():
    from models import tablas
    db.create_all()




if __name__ == '__main__':
    app.run(host='0.0.0.0', debug=True)

