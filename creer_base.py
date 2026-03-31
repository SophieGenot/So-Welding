from app import app, db

with app.app_context():
    db.create_all()
    print("SUCCÈS : La table 'service' est créée !")