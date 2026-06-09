from flask import Flask
from config import Config
from models import db
from routes import main

def create_app():
    app = Flask(__name__)  # dis a flask ou chercher les fichier static ou templates
    app.config.from_object(Config)  #On injecte les variables de configuration de notre classe Config
    
    # Initialisation de la base de données et le connecte a notre appli
    db.init_app(app)
    
    # Enregistrement des routes et de lier tt les url dans notre appli
    app.register_blueprint(main)
    
    # Création automatique des tables
    with app.app_context():
        db.create_all()
        
    return app 

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True)
