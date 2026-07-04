from flask import Blueprint, render_template, request, redirect, url_for, flash
from models import db, Service, Realisation, Message
from utils import requires_auth, save_and_process_image 

admin_bp = Blueprint('admin', __name__)
@admin_bp.before_request
@requires_auth
def enforce_security():
    pass

@admin_bp.route('/admin', methods=['GET', 'POST'])
def admin():
    if request.method == 'POST':
        # 1. AJOUT D'UNE PRESTATION
        if 'nom' in request.form: 
            nom = request.form.get('nom')
            desc = request.form.get('description')
            file = request.files.get('image')
            filename = save_and_process_image(file)
            
            if filename:
                nouveau_s = Service(nom=nom, description=desc, image_filename=filename)
                db.session.add(nouveau_s)
        
        # 2. AJOUT D'UN PROJET (GALERIE)
        elif 'titre' in request.form:  
            titre = request.form.get('titre')
            desc = request.form.get('description')
            
            file_p = request.files.get('image_principale')
            filename_p = save_and_process_image(file_p)
     
            files_s = request.files.getlist('images_secondaires')
            noms_secondaires = []
            for f in files_s:
                fn = save_and_process_image(f)
                if fn:
                    noms_secondaires.append(fn)
            
            nouveau_p = Realisation(
                titre=titre, 
                description=desc, 
                image_principale=filename_p or "",
                images_galerie=",".join(noms_secondaires)
            )
            db.session.add(nouveau_p)

        db.session.commit()
        flash("Contenu mis à jour avec succès !", "success")
        return redirect(url_for('admin.admin'))

    # AFFICHAGE
    prestations = Service.query.all()
    realisations = Realisation.query.all() 
    messages = Message.query.order_by(Message.id.desc()).all()
    nb_non_lus = Message.query.filter_by(lu=False).count()
    
    return render_template('admin.html', 
                           prestations=prestations, 
                           realisations=realisations, 
                           messages=messages, 
                           nb_non_lus=nb_non_lus)

@admin_bp.route('/delete-message/<int:id>')
def delete_message(id):
    msg = Message.query.get_or_404(id)
    db.session.delete(msg)
    db.session.commit()
    flash("Message supprimé.", "info")
    return redirect(url_for('admin.admin'))

@admin_bp.route('/read-message/<int:id>')
def read_message(id):
    msg = Message.query.get_or_404(id)
    msg.lu = True
    db.session.commit()
    return redirect(url_for('admin.admin'))

@admin_bp.route('/delete-service/<int:id>')
def delete_service(id):
    s = Service.query.get_or_404(id)
    db.session.delete(s)
    db.session.commit()
    return redirect(url_for('admin.admin'))

@admin_bp.route('/delete-realisation/<int:id>')
def delete_realisation(id):
    p = Realisation.query.get_or_404(id)
    db.session.delete(p)
    db.session.commit()
    return redirect(url_for('admin.admin'))





