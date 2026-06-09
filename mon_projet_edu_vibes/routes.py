from flask import Blueprint, render_template, redirect, url_for, request, session, jsonify
from models import db, User, Score
from utils import get_quiz_questions

main = Blueprint('main', __name__) #initialisation de notre url

@main.route('/')
def home():
    if 'user_id' in session:
        return redirect(url_for('main.dashboard'))
    return render_template('login.html')

@main.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form.get('username')
        email = request.form.get('email')
        password = request.form.get('password')
        
        # Vérifier si l'utilisateur existe déjà
        user_exists = User.query.filter((User.username == username) | (User.email == email)).first()
        if user_exists:
            return render_template('register.html', error="Nom d'utilisateur ou email déjà pris.") #register.html page d'inscription
        
        new_user = User(username=username, email=email)
        new_user.set_password(password) # Hachage du mot de passe dans model.py
        
        db.session.add(new_user)
        db.session.commit() #valider le transaction c-a-d de maniere definitif
        return redirect(url_for('main.home'))
        
    return render_template('register.html')

@main.route('/login', methods=['POST'])
def login():
    email = request.form.get('email')
    password = request.form.get('password')
    
    user = User.query.filter_by(email=email).first()
    if user and user.check_password(password):
        session['user_id'] = user.id
        session['username'] = user.username
        return redirect(url_for('main.dashboard')) # dashboard = menu principale
    
    return render_template('login.html', error="Identifiants incorrects.")

@main.route('/dashboard')
def dashboard():
    if 'user_id' not in session:
        return redirect(url_for('main.home')) #home = login
    return render_template('dashboard.html', username=session['username'])

@main.route('/quiz/<theme>/<level>')
def quiz(theme, level):
    if 'user_id' not in session:
        return redirect(url_for('main.home'))
    
    questions = get_quiz_questions().get(theme, {}).get(level, [])
    return render_template('quiz.html', theme=theme, level=level, questions=questions)

@main.route('/save_score', methods=['POST'])
def save_score():
    if 'user_id' not in session:
        return jsonify({"status": "error", "message": "Non connecté"}), 401
    
    data = request.get_json()
    new_score = Score(
        user_id=session['user_id'],
        theme=data.get('theme'),
        level=data.get('level'),
        score_value=data.get('score')
    )
    db.session.add(new_score)
    db.session.commit()
    return jsonify({"status": "success"})

@main.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('main.home'))
