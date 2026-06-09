import os

class Config:
    # Clé secrète pour sécuriser les sessions
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'cle_secrete_du_quiz_eduvibe'
    # Emplacement de la base de données SQLite
    SQLALCHEMY_DATABASE_URI = 'sqlite:///eduvibe.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
