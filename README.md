# VITALIS - Preventive Cancer Risk Awareness System

VITALIS is an AI-driven web application designed to raise awareness about cancer risks based on lifestyle and environmental factors. It analyzes user data (smoking, diet, exposure) and provides a risk probability estimation using Machine Learning.

## 🚀 Features
*   **Preventive Assessment**: Analyzes lifestyle habits to predict potential risks.
*   **AI-Powered**: Uses Random Forest models trained on synthetic medical data.
*   **Secure Authentication**:
    *   User Registration & Login (Password Hashing)
    *   Role-Based Access Control (User/Admin)
*   **Admin Dashboard**:
    *   Monitor all user assessments.
    *   Real-time **High Risk Alerts**.
*   **Interactive UI**: Mobile-responsive, split-screen designs.

## 🛠️ Tech Stack
*   **Backend**: Python (Flask), Werkzeug Security
*   **ML**: Scikit-Learn, Pandas
*   **Database**: MongoDB (Atlas)
*   **Frontend**: HTML5, CSS3, Jinja2

## 📦 Setup Instructions

### 1. Prerequisites
*   Python 3.8+
*   MongoDB Account (Atlas)

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Initialize ML Models
```bash
python models/synthetic_data_generator.py
python models/train_model.py
```

## Running the Application (Recommended)

The easiest way to run the application is to use the provided `run_server.bat` script. This will automatically install dependencies and handle server restarts.

1. Double-click `run_server.bat`
2. Open your browser to `http://127.0.0.1:5000`

### Offline Mode (Robust Fallback)
If the application cannot connect to the configured MongoDB (remote or local), it will automatically switch to **Offline Mode**.
- Data will be saved to a local file: `local_db.json`
- Login and Registration will work normally.
- This ensures the application is always usable.

## Manual Run (Advanced)

1. **Install Dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the Application:**
   ```bash
   python app.py
   ```

### 5. Accounts
*   **Register New User**: Go to `/register`
*   **Admin Access**: (Manually defined in DB or created via script). 
    *   *Tip for Demo*: Register a user named `admin` and manually change their role to `admin` in MongoDB, or modify the code to auto-grant admin for testing.

## ⚠️ Disclaimer
**VITALIS is an awareness tool ONLY.** It does not provide medical diagnoses. Always consult a qualified healthcare professional for medical advice and screening.
"# VITALIS-AI-Cancer-Risk-System" 
