import os
from datetime import datetime
from flask import Flask
from dotenv import load_dotenv

load_dotenv()

from models import db
from routes import main_bp
from admin_routes import admin_bp

def create_app():
    app = Flask(__name__)

    app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY')
    app.config['UPLOAD_FOLDER'] = 'static/uploads'

    basedir = os.path.abspath(os.path.dirname(__file__))
    db_path = os.path.join(basedir, 'site.db') 
    
    app.config['SQLALCHEMY_DATABASE_URI'] = f'sqlite:///{db_path}'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    db.init_app(app)

    @app.context_processor
    def inject_last_updated():
        try:
            if os.path.exists(db_path):
                timestamp = os.path.getmtime(db_path)
                date_maj = datetime.fromtimestamp(timestamp).strftime('%d/%m/%Y')
            else:
                date_maj = datetime.now().strftime('%d/%m/%Y')
        except OSError:
            date_maj = datetime.now().strftime('%d/%m/%Y')
            
        return dict(derniere_maj=date_maj)

    app.register_blueprint(main_bp)
    app.register_blueprint(admin_bp)

    return app

app = create_app()

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)



