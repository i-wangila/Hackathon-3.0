from flask import Flask, render_template, request, jsonify, redirect, url_for, flash
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import requests
import json
import os
from werkzeug.security import generate_password_hash, check_password_hash
from flask_login import LoginManager, UserMixin, login_user, login_required, logout_user, current_user

# Create Flask app with custom template and static folder paths
app = Flask(__name__, 
            template_folder='../frontend/templates',
            static_folder='../frontend/static')

app.config['SECRET_KEY'] = 'your-secret-key-here'
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql://root:password@localhost/wellness_db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'

# Database Models
class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(120), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    mood_entries = db.relationship('MoodEntry', backref='user', lazy=True)
    service_requests = db.relationship('ServiceRequest', backref='user', lazy=True)

class MoodEntry(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    entry_text = db.Column(db.Text, nullable=False)
    sentiment_score = db.Column(db.Float, nullable=False)
    emotion_label = db.Column(db.String(50), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class ServiceProvider(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    specialization = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text, nullable=False)
    contact_email = db.Column(db.String(120), nullable=False)
    contact_phone = db.Column(db.String(20), nullable=False)
    location = db.Column(db.String(200), nullable=False)
    rating = db.Column(db.Float, default=0.0)
    image_url = db.Column(db.String(200), nullable=True)

class ServiceRequest(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    provider_id = db.Column(db.Integer, db.ForeignKey('service_provider.id'), nullable=False)
    request_type = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text, nullable=False)
    status = db.Column(db.String(20), default='pending')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    provider = db.relationship('ServiceProvider', backref='requests')

class PaymentPlan(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text, nullable=False)
    price = db.Column(db.Float, nullable=False)
    duration = db.Column(db.String(50), nullable=False)
    features = db.Column(db.Text, nullable=False)

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

# Hugging Face API for sentiment analysis
def analyze_sentiment(text):
    API_URL = "https://api-inference.huggingface.co/models/cardiffnlp/twitter-roberta-base-sentiment-latest"
    headers = {"Authorization": "Bearer hf_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"}  # Replace with your API key
    
    try:
        response = requests.post(API_URL, headers=headers, json={"inputs": text})
        result = response.json()
        
        if isinstance(result, list) and len(result) > 0:
            scores = result[0]
            # Map labels to emotions
            label_mapping = {
                'LABEL_0': 'negative',
                'LABEL_1': 'neutral', 
                'LABEL_2': 'positive'
            }
            
            max_score = max(scores, key=lambda x: x['score'])
            emotion = label_mapping.get(max_score['label'], 'neutral')
            score = max_score['score']
            
            return emotion, score
        else:
            return 'neutral', 0.5
    except Exception as e:
        print(f"Error in sentiment analysis: {e}")
        return 'neutral', 0.5

# Routes
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/services')
def services():
    return render_template('services.html')

@app.route('/providers')
def providers():
    return render_template('providers.html')

@app.route('/pricing')
def pricing():
    # Sample pricing plans - in a real app, this would come from a database
    plans = [
        {
            'name': 'Basic Care',
            'description': 'Essential mental health support for individuals',
            'price': 15000,
            'duration': 'month',
            'features': '4 Individual Therapy Sessions, Basic Assessment, Email Support, Progress Tracking'
        },
        {
            'name': 'Comprehensive Care',
            'description': 'Complete mental wellness package with multiple services',
            'price': 25000,
            'duration': 'month',
            'features': '8 Individual Therapy Sessions, Family Therapy Session, Wellness Assessment, 24/7 Crisis Support, Mobile App Access'
        },
        {
            'name': 'Premium Wellness',
            'description': 'Full-service mental health care with premium features',
            'price': 35000,
            'duration': 'month',
            'features': '12 Individual Therapy Sessions, 2 Family Therapy Sessions, Psychiatric Consultation, Group Therapy, Wellness Coaching, Priority Booking'
        }
    ]
    return render_template('pricing.html', plans=plans)

@app.route('/contact')
def contact():
    return render_template('contact.html')

@app.route('/services')
def services():
    return render_template('services.html')

@app.route('/providers')
def providers():
    providers = ServiceProvider.query.all()
    return render_template('providers.html', providers=providers)

@app.route('/pricing')
def pricing():
    plans = PaymentPlan.query.all()
    return render_template('pricing.html', plans=plans)

@app.route('/contact')
def contact():
    return render_template('contact.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        email = request.form['email']
        password = request.form['password']
        
        if User.query.filter_by(username=username).first():
            flash('Username already exists')
            return redirect(url_for('register'))
        
        if User.query.filter_by(email=email).first():
            flash('Email already registered')
            return redirect(url_for('register'))
        
        user = User(username=username, email=email, password_hash=generate_password_hash(password))
        db.session.add(user)
        db.session.commit()
        
        flash('Registration successful! Please login.')
        return redirect(url_for('login'))
    
    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        user = User.query.filter_by(username=username).first()
        
        if user and check_password_hash(user.password_hash, password):
            login_user(user)
            return redirect(url_for('dashboard'))
        else:
            flash('Invalid username or password')
    
    return render_template('login.html')

@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('index'))

@app.route('/dashboard')
@login_required
def dashboard():
    recent_entries = MoodEntry.query.filter_by(user_id=current_user.id).order_by(MoodEntry.created_at.desc()).limit(5).all()
    return render_template('dashboard.html', recent_entries=recent_entries)

@app.route('/mood-journal')
@login_required
def mood_journal():
    return render_template('mood_journal.html')

@app.route('/api/mood-entry', methods=['POST'])
@login_required
def add_mood_entry():
    data = request.get_json()
    entry_text = data.get('entry_text')
    
    if not entry_text:
        return jsonify({'error': 'Entry text is required'}), 400
    
    # Analyze sentiment using Hugging Face API
    emotion, score = analyze_sentiment(entry_text)
    
    # Create mood entry
    mood_entry = MoodEntry(
        user_id=current_user.id,
        entry_text=entry_text,
        sentiment_score=score,
        emotion_label=emotion
    )
    
    db.session.add(mood_entry)
    db.session.commit()
    
    return jsonify({
        'success': True,
        'emotion': emotion,
        'score': score,
        'entry_id': mood_entry.id
    })

@app.route('/api/mood-data')
@login_required
def get_mood_data():
    entries = MoodEntry.query.filter_by(user_id=current_user.id).order_by(MoodEntry.created_at.desc()).limit(30).all()
    
    data = {
        'labels': [],
        'scores': [],
        'emotions': []
    }
    
    for entry in reversed(entries):
        data['labels'].append(entry.created_at.strftime('%Y-%m-%d'))
        data['scores'].append(entry.sentiment_score)
        data['emotions'].append(entry.emotion_label)
    
    return jsonify(data)

@app.route('/service-providers')
@login_required
def service_providers():
    providers = ServiceProvider.query.all()
    return render_template('service_providers.html', providers=providers)

@app.route('/wellness-assessment')
@login_required
def wellness_assessment():
    return render_template('wellness_assessment.html')

@app.route('/api/assessment', methods=['POST'])
@login_required
def process_assessment():
    data = request.get_json()
    answers = data.get('answers', {})
    
    # Simple scoring system based on answers
    score = 0
    recommendations = []
    
    # Mental health questions
    if answers.get('sleep_quality') in ['poor', 'very_poor']:
        score += 2
        recommendations.append('Consider speaking with a sleep specialist')
    
    if answers.get('stress_level') in ['high', 'very_high']:
        score += 3
        recommendations.append('Stress management techniques recommended')
    
    if answers.get('mood_frequency') in ['often', 'always']:
        score += 3
        recommendations.append('Mental health professional consultation advised')
    
    # Determine service provider type based on score
    if score >= 6:
        provider_type = 'mental_health'
        urgency = 'high'
    elif score >= 3:
        provider_type = 'counseling'
        urgency = 'medium'
    else:
        provider_type = 'wellness_coach'
        urgency = 'low'
    
    # Get relevant providers
    providers = ServiceProvider.query.filter_by(specialization=provider_type).limit(3).all()
    
    return jsonify({
        'score': score,
        'recommendations': recommendations,
        'provider_type': provider_type,
        'urgency': urgency,
        'providers': [{
            'id': p.id,
            'name': p.name,
            'specialization': p.specialization,
            'description': p.description,
            'contact_email': p.contact_email,
            'rating': p.rating
        } for p in providers]
    })

@app.route('/api/connect-provider', methods=['POST'])
@login_required
def connect_provider():
    data = request.get_json()
    provider_id = data.get('provider_id')
    request_type = data.get('request_type')
    description = data.get('description')
    
    service_request = ServiceRequest(
        user_id=current_user.id,
        provider_id=provider_id,
        request_type=request_type,
        description=description
    )
    
    db.session.add(service_request)
    db.session.commit()
    
    return jsonify({'success': True, 'message': 'Connection request sent successfully!'})

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
        
        # Add sample service providers if none exist
        if not ServiceProvider.query.first():
            providers = [
                ServiceProvider(
                    name="Dr. Charles Mbabu",
                    specialization="mental_health",
                    description="Licensed clinical psychologist specializing in anxiety, depression, and trauma therapy with 15+ years experience",
                    contact_email="charles.mbabu@wellnesscheck.com",
                    contact_phone="+254740109195",
                    location="GreyPark Buildings, Eastern Bypass Rd, Utawala, Nairobi, Kenya",
                    rating=4.9,
                    image_url="/static/images/providers/charles-mbabu.jpg"
                ),
                ServiceProvider(
                    name="Dr. Mary Kamatu",
                    specialization="counseling",
                    description="Professional counselor with 12+ years experience in relationship therapy, family counseling, and stress management",
                    contact_email="mary.kamatu@wellnesscheck.com",
                    contact_phone="+254740109196",
                    location="GreyPark Buildings, Eastern Bypass Rd, Utawala, Nairobi, Kenya",
                    rating=4.8,
                    image_url="/static/images/providers/mary-kamatu.jpg"
                ),
                ServiceProvider(
                    name="Monica Nyatich",
                    specialization="wellness_coach",
                    description="Certified wellness coach helping clients achieve work-life balance, mindfulness, and holistic wellness",
                    contact_email="monica.nyatich@wellnesscheck.com",
                    contact_phone="+254740109197",
                    location="GreyPark Buildings, Eastern Bypass Rd, Utawala, Nairobi, Kenya",
                    rating=4.7,
                    image_url="/static/images/providers/monica-nyatich.jpg"
                ),
                ServiceProvider(
                    name="Dr. Isaac Wangila",
                    specialization="mental_health",
                    description="Psychiatrist specializing in mood disorders, ADHD, and adolescent mental health",
                    contact_email="isaac.wangila@wellnesscheck.com",
                    contact_phone="+254740109198",
                    location="GreyPark Buildings, Eastern Bypass Rd, Utawala, Nairobi, Kenya",
                    rating=4.9,
                    image_url="/static/images/providers/isaac-wangila.jpg"
                ),
                ServiceProvider(
                    name="Grace Wanjiku",
                    specialization="counseling",
                    description="Marriage and family therapist with expertise in cultural sensitivity and community mental health",
                    contact_email="grace.wanjiku@wellnesscheck.com",
                    contact_phone="+254740109199",
                    location="GreyPark Buildings, Eastern Bypass Rd, Utawala, Nairobi, Kenya",
                    rating=4.6,
                    image_url="/static/images/providers/grace-wanjiku.jpg"
                )
            ]
            
            for provider in providers:
                db.session.add(provider)
            
            db.session.commit()
        
        # Add payment plans if none exist
        if not PaymentPlan.query.first():
            plans = [
                PaymentPlan(
                    name="Basic Wellness",
                    description="Essential mental health support for individuals",
                    price=5000.00,
                    duration="Monthly",
                    features="Initial consultation, 2 therapy sessions, mood tracking, basic support"
                ),
                PaymentPlan(
                    name="Comprehensive Care",
                    description="Complete mental health and wellness package",
                    price=12000.00,
                    duration="Monthly",
                    features="Unlimited therapy sessions, wellness coaching, family counseling, 24/7 support"
                ),
                PaymentPlan(
                    name="Premium Wellness",
                    description="Elite mental health care with personalized attention",
                    price=25000.00,
                    duration="Monthly",
                    features="All services, priority scheduling, home visits, medication management, crisis intervention"
                )
            ]
            
            for plan in plans:
                db.session.add(plan)
            
            db.session.commit()
    
    app.run(debug=True)
