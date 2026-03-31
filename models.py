from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class Service(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nom = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text, nullable=False)
    image_filename = db.Column(db.String(100), nullable=True)

class Realisation(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    titre = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text, nullable=True)
    image_principale = db.Column(db.String(100), nullable=False)
    images_galerie = db.Column(db.Text, nullable=True)

class Message(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(120), nullable=False)
    description = db.Column(db.Text, nullable=False)
    telephone = db.Column(db.String(20), nullable=True) 
    demande_rappel = db.Column(db.Boolean, default=False)
    lu = db.Column(db.Boolean, default=False)
    photo_1 = db.Column(db.String(100), nullable=True) 
    photo_2 = db.Column(db.String(100), nullable=True)