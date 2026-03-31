import os
import json
import requests
from functools import wraps
from flask import request, Response, current_app
from PIL import Image 
from werkzeug.utils import secure_filename

def check_auth(username, password):
    admin_user = os.environ.get('ADMIN_USER')
    admin_pass = os.environ.get('ADMIN_PASS')
    
    if not admin_user or not admin_pass:
        return False
        
    return username == admin_user and password == admin_pass

def requires_auth(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        auth = request.authorization
        if not auth or not check_auth(auth.username, auth.password):
            return Response(
                'Accès refusé. Veuillez vous connecter.', 401,
                {'WWW-Authenticate': 'Basic realm="Login Required"'}
            )
        return f(*args, **kwargs)
    return decorated

def envoyer_notification_push(email, tel, message_content):
    pb_token = os.environ.get('PUSHBULLET_TOKEN')
    
    if not pb_token:
        print("Erreur : Aucun token Pushbullet trouvé.")
        return False

    corps_texte = f"Client : {email}\nTél : {tel}\nMessage : {message_content}"

    data = {
        "type": "note",
        "title": "Nouveau message - So Welding",
        "body": corps_texte
    }

    try:
        response = requests.post(
            'https://api.pushbullet.com/v2/pushes',
            data=json.dumps(data),
            headers={'Access-Token': pb_token, 'Content-Type': 'application/json'},
            timeout=5
        )
        return response.status_code == 200
    except Exception as e:
        print(f"Erreur notification : {e}")
        return False

# --- PILLOW ---
def save_and_process_image(file, folder='uploads', size=(800, 800)):

    if file and file.filename != '':
        filename = secure_filename(file.filename)
        filepath = os.path.join(current_app.root_path, 'static', folder, filename)
        
        try:
            img = Image.open(file)
            img.thumbnail(size) 
            img.save(filepath, optimize=True, quality=80)
            return filename
        except Exception as e:
            print(f"Erreur lors du traitement Pillow : {e}")
            return None
            
    return None