from flask import Flask
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

def create_app():
    app = Flask("__name__")
    app.config["SECRET_KEY"] = "123"
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///app.db"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
    
    db.init_app(app)
    
      # 🔴 IMPORTA OS MODELS (obrigatório)
    from app import models

    # 🔴 CRIA AS TABELAS
    with app.app_context():
        db.create_all()
    
    from app.auth import auth_pb
    from app.main import main_pb
    from app.mensagens import mensagens_pb
    from app.user import user_pb
    
    app.register_blueprint(auth_pb)
    app.register_blueprint(main_pb)
    app.register_blueprint(mensagens_pb)
    app.register_blueprint(user_pb)
    
    return app