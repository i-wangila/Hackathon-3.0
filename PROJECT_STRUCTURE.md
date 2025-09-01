# 📁 Wellness Check - Project Structure

## 🏗️ Organized Folder Structure

The Wellness Check project has been organized into clear frontend and backend separation for better maintainability and development workflow.

```
wellness-check/
├── 📁 backend/                    # Backend (Python/Flask)
│   ├── 📄 app.py                  # Main Flask application
│   ├── 📄 requirements.txt        # Python dependencies
│   ├── 📄 env.example            # Environment variables template
│   └── 📄 .gitignore             # Git ignore rules
│
├── 📁 frontend/                   # Frontend (HTML/CSS/JS)
│   ├── 📁 templates/             # HTML templates
│   │   ├── 📄 base.html          # Base template with navigation
│   │   ├── 📄 index.html         # Homepage
│   │   ├── 📄 about.html         # About page
│   │   ├── 📄 services.html      # Services page
│   │   ├── 📄 providers.html     # Team/Providers page
│   │   ├── 📄 pricing.html       # Pricing page
│   │   ├── 📄 contact.html       # Contact page
│   │   ├── 📄 login.html         # Login page
│   │   ├── 📄 register.html      # Registration page
│   │   ├── 📄 dashboard.html     # User dashboard
│   │   ├── 📄 mood_journal.html  # AI Mood Journal
│   │   ├── 📄 wellness_assessment.html # Wellness assessment
│   │   └── 📄 service_providers.html   # Service providers
│   │
│   └── 📁 static/                # Static assets
│       ├── 📁 css/               # Stylesheets
│       │   └── 📄 custom.css     # Custom styles
│       ├── 📁 js/                # JavaScript files
│       │   └── 📄 main.js        # Main JavaScript
│       └── 📁 images/            # Images and media
│           └── 📁 providers/     # Provider photos
│
├── 📄 run.py                     # Main application runner
├── 📄 test_setup.py              # Setup verification script
├── 📄 TESTING_GUIDE.md           # Comprehensive testing guide
├── 📄 PROJECT_STRUCTURE.md       # This file
├── 📄 SETUP.md                   # Setup instructions
└── 📄 README.md                  # Project documentation
```

## 🚀 How to Test the Website

### Quick Start (5 minutes)

1. **Navigate to project directory**
   ```bash
   cd wellness-check
   ```

2. **Run setup verification**
   ```bash
   python test_setup.py
   ```

3. **Start the application**
   ```bash
   python run.py
   ```

4. **Open your browser**
   Navigate to: `http://localhost:5000`

### Detailed Testing Steps

#### Step 1: Environment Setup
```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r backend/requirements.txt
```

#### Step 2: Database Configuration
```bash
# Copy environment template
cp backend/env.example backend/.env

# Edit .env file with your database credentials
# DATABASE_URL=mysql://username:password@localhost/wellness_db
```

#### Step 3: Database Setup
```sql
-- Create database
CREATE DATABASE wellness_db;

-- Create user (optional)
CREATE USER 'wellness_user'@'localhost' IDENTIFIED BY 'your_password';
GRANT ALL PRIVILEGES ON wellness_db.* TO 'wellness_user'@'localhost';
FLUSH PRIVILEGES;
```

#### Step 4: Run Application
```bash
# Start the Flask application
python run.py
```

## 🧪 Testing Checklist

### ✅ Frontend Testing
- [ ] **Homepage**: Hero section, navigation, responsive design
- [ ] **About Page**: Company info, team profiles, contact details
- [ ] **Services Page**: Service descriptions, pricing, booking buttons
- [ ] **Providers Page**: Kenyan professionals, contact info, specializations
- [ ] **Pricing Page**: Payment plans, Intasend integration, payment modal
- [ ] **Contact Page**: Contact form, location info, FAQ section

### ✅ Backend Testing
- [ ] **User Authentication**: Registration, login, logout
- [ ] **Mood Journal**: AI sentiment analysis, data storage, charts
- [ ] **Wellness Assessment**: Questionnaire, scoring, provider matching
- [ ] **Database Operations**: User creation, mood entries, service requests
- [ ] **API Endpoints**: All routes working correctly

### ✅ Payment Integration
- [ ] **Intasend Setup**: Payment modal, form validation
- [ ] **Mobile Money**: M-Pesa, Airtel Money integration
- [ ] **Card Payments**: Visa, Mastercard processing
- [ ] **Error Handling**: Invalid payment scenarios

### ✅ Cross-Browser Testing
- [ ] **Desktop**: Chrome, Firefox, Safari, Edge
- [ ] **Mobile**: Chrome Mobile, Safari Mobile, Samsung Internet
- [ ] **Responsive Design**: All screen sizes working

## 🔧 Development Workflow

### Frontend Development
```bash
# Edit templates
frontend/templates/

# Edit styles
frontend/static/css/custom.css

# Edit JavaScript
frontend/static/js/main.js
```

### Backend Development
```bash
# Edit Flask app
backend/app.py

# Add dependencies
backend/requirements.txt

# Configure environment
backend/.env
```

### Running Tests
```bash
# Verify setup
python test_setup.py

# Start application
python run.py

# Access application
http://localhost:5000
```

## 📱 Mobile Testing

### Android Testing
1. Enable Developer Options
2. Enable USB Debugging
3. Connect device to computer
4. Test responsive design
5. Verify touch interactions

### iOS Testing
1. Use Safari Developer Tools
2. Test on different iPhone models
3. Verify iOS-specific features
4. Check Safari compatibility

## 🐛 Troubleshooting

### Common Issues

#### Database Connection Error
```bash
# Check MySQL service
sudo systemctl status mysql

# Verify credentials in .env file
cat backend/.env
```

#### Flask Import Error
```bash
# Ensure correct directory
cd wellness-check
python run.py
```

#### Static Files Not Loading
```bash
# Check file paths in templates
# Verify static folder structure
ls frontend/static/
```

#### Payment Integration Issues
```bash
# Check API keys in environment
# Verify network connectivity
# Test with sandbox environment
```

## 📊 Performance Metrics

### Benchmarks
- **Page Load Time**: < 3 seconds
- **Time to Interactive**: < 5 seconds
- **Mobile Performance**: > 80/100 (Lighthouse)
- **Accessibility Score**: > 90/100

### User Experience
- **Navigation Success Rate**: > 95%
- **Form Completion Rate**: > 90%
- **Payment Success Rate**: > 98%
- **Mobile Usability**: > 85%

## 🚀 Deployment

### Production Setup
```bash
# Install production dependencies
pip install gunicorn

# Configure production environment
# Set FLASK_ENV=production
# Configure production database
# Enable SSL certificate
# Set up domain configuration
```

### Monitoring
- Database connectivity
- API endpoint responses
- Payment gateway status
- Error logging and tracking

## 📞 Support

### Getting Help
- **Documentation**: Check README.md and TESTING_GUIDE.md
- **Issues**: Create detailed GitHub issue
- **Community**: Join developer community

### Contact Information
- **Email**: support@wellnesscheck.com
- **Phone**: +254 740 109 195
- **Office**: GreyPark Buildings, Eastern Bypass Rd, Utawala, Nairobi, Kenya

---

**🌟 Wellness Check - Making mental health care accessible to all Kenyans 🇰🇪**

The project is now properly organized with clear separation between frontend and backend components, making it easier to develop, test, and maintain.
