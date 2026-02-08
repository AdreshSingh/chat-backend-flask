from flask import Flask
from flask_cors import CORS
from .config import Config
from .extensions import db, jwt, migrate

def create_app(config_class=Config):
    app = Flask(__name__, instance_relative_config=False)
    app.config.from_object(config_class)

    CORS(app, resources={r'/api/*': {'origins': '*'}})
    
    db.init_app(app)
    jwt.init_app(app)
    migrate.init_app(app, db)

    from .api import api_bp
    app.register_blueprint(api_bp, url_prefix='/api')

    with app.app_context():
        db.create_all()

    return app
