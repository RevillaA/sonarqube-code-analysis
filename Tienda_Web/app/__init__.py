# app/__init__.py
from flask import Flask
from flask_mysqldb import MySQL
from config import Config
import os
import secrets
from flask_wtf import CSRFProtect

mysql = MySQL()
csrf = CSRFProtect()

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    secret = os.environ.get('SECRET_KEY')
    if not secret:
        raise RuntimeError("SECRET_KEY no definido en la variable de entorno. No se puede iniciar la aplicación en producción.")
    app.config['SECRET_KEY'] = secret

    mysql.init_app(app)
    csrf.init_app(app) 

    from .routes import main
    app.register_blueprint(main)

    return app
