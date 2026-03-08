from flask import Flask, render_template, request, jsonify, redirect, url_for, session, flash
from werkzeug.security import generate_password_hash, check_password_hash
from functools import wraps
from utils.database import get_db
from utils.preprocessing import preprocess_input
import joblib
import os
import datetime
from datetime import timedelta

app = Flask(__name__)
# Secure secret key for session management
app.secret_key = os.getenv('SECRET_KEY', 'default_dev_secret_key_12345')
app.permanent_session_lifetime = timedelta(days=7) # Remember me for 7 days

db = get_db()
users_collection = db['users'] if db is not None else None
# New collection for health assessments
assessments_collection = db['assessments'] if db is not None else None

# Load Models
CANCER_MODEL_PATH = 'models/cancer_model.pkl'
RISK_MODEL_PATH = 'models/risk_model.pkl'

cancer_model = None
risk_model = None

if os.path.exists(CANCER_MODEL_PATH):
    cancer_model = joblib.load(CANCER_MODEL_PATH)
if os.path.exists(RISK_MODEL_PATH):
    risk_model = joblib.load(RISK_MODEL_PATH)

# Authentication Decorator
def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user' not in session:
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

def admin_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user' not in session or session.get('role') != 'admin':
            return render_template('login.html', error="Admin Access Required")
        return f(*args, **kwargs)
    return decorated_function

@app.route('/register', methods=['GET', 'POST'])
def register():
    if users_collection is None:
        return render_template('register.html', error="Database Connection Failed. Cannot Register.")
        
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        role = 'user' # Default role
        
        # Check if user exists
        if users_collection.find_one({'username': username}):
            return render_template('register.html', error="Username already exists")
            
        hashed_password = generate_password_hash(password)
        users_collection.insert_one({
            'username': username,
            'password': hashed_password,
            'role': role,
            'created_at': datetime.datetime.now()
        })
        return redirect(url_for('login'))
    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        if users_collection is None:
             # Demo fallback if DB is down
             username = request.form.get('username')
             password = request.form.get('password')
             if username == 'admin' and password == 'password':
                 session.permanent = True
                 session['user'] = username
                 session['role'] = 'admin'
                 return redirect(url_for('admin_dashboard'))
                 
             return render_template('login.html', error="Database Down. Login Unavailable (Try admin/password for demo)")
        
        username = request.form.get('username')
        password = request.form.get('password')
        
        user = users_collection.find_one({'username': username})
        
        if user and check_password_hash(user['password'], password):
            session.permanent = True
            session['user'] = username
            session['role'] = user.get('role', 'user')
            
            if session['role'] == 'admin':
                return redirect(url_for('admin_dashboard'))
            return redirect(url_for('home'))
        else:
            return render_template('login.html', error="Invalid username or password")
            
    return render_template('login.html')

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))

@app.route('/admin')
@admin_required
def admin_dashboard():
    assessments = []
    
    if assessments_collection is None:
        flash("Database not connected. Showing empty dashboard.", "warning")
    else:
        try:
            # Fetch assessments, sort by date descending
            cursor = assessments_collection.find().sort('date', -1)
            assessments = list(cursor)
        except Exception as e:
            print(f"Error fetching admin dashboard data: {e}")
            flash("Error loading some data. Check server logs.", "error")

    return render_template('admin_dashboard.html', assessments=assessments)

@app.route('/')
@login_required
def home():
    return render_template('index.html')

@app.route('/assess')
@login_required
def assess():
    return render_template('questionnaire.html')

@app.route('/predict', methods=['POST'])
@login_required
def predict():
    if not cancer_model or not risk_model:
        return jsonify({'error': 'Models not loaded. Please train them first.'}), 500

    form_data = request.form
    
    try:
        # Preprocess Data
        input_df = preprocess_input(form_data)
        
        # Predict
        predicted_cancer = cancer_model.predict(input_df)[0]
        predicted_risk = risk_model.predict(input_df)[0]
        
        # Probability (if supported)
        cancer_probs = cancer_model.predict_proba(input_df)[0]
        risk_probs = risk_model.predict_proba(input_df)[0]
        
        # Determine functionality of Alert
        is_high_risk = (predicted_risk == 'High')
        
        # Save Result to DB (Only if DB is connected)
        if assessments_collection is not None:
            try:
                record = {
                    'username': session.get('user', 'Anonymous'),
                    'date': datetime.datetime.now(),
                    'input': form_data.to_dict(),
                    'prediction': {
                        'cancer_type': predicted_cancer,
                        'risk_level': predicted_risk,
                        'probability': float(max(cancer_probs))
                    },
                    'alert': is_high_risk # Flag for Admin Dashboard
                }
                assessments_collection.insert_one(record)
            except Exception as e:
                print(f"Error saving to DB: {e}")
        else:
             # Transient record
             record = {
                'username': session.get('user', 'Anonymous'),
                'date': datetime.datetime.now(),
                'input': form_data.to_dict(),
                'prediction': {
                    'cancer_type': predicted_cancer,
                    'risk_level': predicted_risk,
                    'probability': float(max(cancer_probs))
                },
                'alert': is_high_risk
            }
        
        return render_template('dashboard.html', 
                               result=record, 
                               prob=round(max(risk_probs)*100, 1))
                               
    except Exception as e:
        return f"An error occurred: {str(e)}", 500

@app.route('/dashboard')
def dashboard():
    # Show dummy or latest data
    return render_template('dashboard.html', result=None)

if __name__ == '__main__':
    app.run(debug=True, port=5000)
