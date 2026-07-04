from flask import Blueprint, render_template, request, redirect, url_for, flash
from models import db, Message, Service, Realisation 
from utils import envoyer_notification_push, save_and_process_image

main_bp = Blueprint('main', __name__)

@main_bp.route('/')
def index():
    prestations = Service.query.all()
    return render_template('index.html', prestations=prestations)

@main_bp.route('/realisations')
def realisations_page():
    projets = Realisation.query.all()
    return render_template('realisations.html', photos=projets)

@main_bp.route('/realisations/<int:id>')
def projet_detail(id):
    projet = Realisation.query.get_or_404(id)
    liste_images = []
    if projet.images_galerie:
        liste_images = projet.images_galerie.split(',')
    return render_template('projet_detail.html', projet=projet, images=liste_images)

@main_bp.route('/contact')
def contact():
    return render_template('contact.html')

@main_bp.route('/submit-message', methods=['POST'])
def submit_message():
    email = request.form.get('email')
    description = request.form.get('description')
    rappel = request.form.get('rappel') == 'on'
    telephone = request.form.get('telephone')
 
    if not email or "@" not in email:
        flash("Veuillez entrer un email valide.", "error")
        return redirect(url_for('main.contact'))

    photos_enregistrees = []
    for i in range(1, 3):
        file = request.files.get(f'photo_{i}')
        filename = save_and_process_image(file)
        photos_enregistrees.append(filename)

    # Création du message en BDD
    nouveau_msg = Message(
        email=email, 
        description=description, 
        demande_rappel=rappel, 
        telephone=telephone,
        photo_1=photos_enregistrees[0], 
        photo_2=photos_enregistrees[1]
    )
    
    try:
        db.session.add(nouveau_msg)
        db.session.commit()

        if rappel and telephone:
            envoyer_notification_push(email, telephone, description)

        flash("Votre demande a bien été envoyée !")
        
    except Exception as e:
        db.session.rollback()
        print(f"Erreur BDD : {e}")
        flash("Une erreur est survenue lors de l'envoi.", "error")

    return redirect(url_for('main.index'))

@main_bp.route('/mentions-legales')
def mentions_legales():
    return render_template('legal_mention.html')