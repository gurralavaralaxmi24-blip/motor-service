from flask import Flask
from flask_cors import CORS
from app.config import config
from app.database.db import init_db
from app.routes import booking_routes, admin_routes, service_routes

def create_app():
    app = Flask(__name__)
    app.config.from_object(config)
    CORS(app)

    init_db()

    app.register_blueprint(booking_routes.bp)
    app.register_blueprint(admin_routes.bp)
    app.register_blueprint(service_routes.bp)

    return app