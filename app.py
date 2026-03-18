from flask import Flask
from utils.db import db
from config.config import Config
from routes.movimientos import movimientos_bp
from flask_cors import CORS

app = Flask(__name__)


CORS(app)

app.config.from_object(Config)
app.register_blueprint(movimientos_bp, url_prefix='/movimientos')


@app.route('/')
def hello():
    return 'Hello, World!'

@app.route('/test')
def test():
    return 'Test successful!'

db.init_app(app)

with app.app_context():
    from models import tablas
    db.create_all()




if __name__ == '__main__':
    app.run(debug=True)

