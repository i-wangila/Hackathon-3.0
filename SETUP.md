# Wellness Check - Setup Guide

## 🌟 **Wellness Check - Kenyan Mental Health Center Website**

A comprehensive mental health and wellness website designed specifically for the Kenyan market, featuring AI-powered mood tracking, professional service provider connections, and secure payment integration with Intasend.

## 🚀 **Quick Start**

### Prerequisites
- Python 3.8 or higher
- MySQL 8.0 or higher
- Git

### Installation Steps

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd wellness-check
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   
   # On Windows
   venv\Scripts\activate
   
   # On macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**
   ```bash
   # Create .env file
   cp .env.example .env
   
   # Edit .env with your credentials
   DATABASE_URL=mysql://username:password@localhost/wellness_db
   HUGGING_FACE_API_KEY=your_api_key_here
   SECRET_KEY=your_secret_key_here
   ```

5. **Set up MySQL database**
   ```sql
   CREATE DATABASE wellness_db;
   CREATE USER 'wellness_user'@'localhost' IDENTIFIED BY 'your_password';
   GRANT ALL PRIVILEGES ON wellness_db.* TO 'wellness_user'@'localhost';
   FLUSH PRIVILEGES;
   ```

6. **Run the application**
   ```bash
   python app.py
   ```

7. **Open your browser**
   Navigate to `http://localhost:5000`

## 🏗️ **Project Structure**

```
wellness-check/
├── app.py                      # Main Flask application
├── requirements.txt            # Python dependencies
├── .env                       # Environment variables
├── .gitignore                 # Git ignore file
├── static/                    # Static assets
│   ├── css/
│   │   └── custom.css        # Custom styles
│   ├── js/
│   │   └── main.js           # Main JavaScript
│   └── images/               # Images and logos
├── templates/                 # HTML templates
│   ├── base.html             # Base template
│   ├── index.html            # Homepage
│   ├── about.html            # About page
│   ├── services.html         # Services page
│   ├── providers.html        # Team/Providers page
│   ├── pricing.html          # Pricing page
│   ├── contact.html          # Contact page
│   ├── login.html            # Login page
│   ├── register.html         # Registration page
│   ├── dashboard.html        # User dashboard
│   ├── mood_journal.html     # AI Mood Journal
│   ├── wellness_assessment.html # Wellness assessment
│   └── service_providers.html   # Service providers
└── README.md                  # Project documentation
```

## 🔧 **Configuration**

### Environment Variables

Create a `.env` file in the root directory:

```env
# Database Configuration
DATABASE_URL=mysql://username:password@localhost/wellness_db

# API Keys
HUGGING_FACE_API_KEY=your_hugging_face_api_key

# Flask Configuration
SECRET_KEY=your_secret_key_here
FLASK_ENV=development
FLASK_DEBUG=True

# Payment Configuration (Intasend)
INTASEND_API_KEY=your_intasend_api_key
INTASEND_API_SECRET=your_intasend_api_secret
```

### Database Configuration

The application uses MySQL with the following models:
- **User**: User accounts and authentication
- **MoodEntry**: AI-analyzed mood journal entries
- **ServiceProvider**: Mental health professionals
- **ServiceRequest**: Client-provider connection requests

## 🌐 **Features**

### Core Features
- **AI-Powered Mood Journal**: Sentiment analysis using Hugging Face API
- **Wellness Assessment**: Comprehensive mental health screening
- **Service Provider Matching**: Connect users with appropriate professionals
- **Secure Payments**: Intasend integration for mobile money and cards
- **Responsive Design**: Mobile-first approach with African-inspired design

### Pages
1. **Homepage**: Hero section, services overview, testimonials
2. **About**: Company story, mission, values, team
3. **Services**: Comprehensive mental health services
4. **Our Team**: Kenyan mental health professionals
5. **Pricing**: Transparent pricing with Intasend payment
6. **Contact**: Contact form and location information
7. **User Portal**: Dashboard, mood journal, assessments

## 💳 **Payment Integration**

### Intasend Setup
1. Create an account at [Intasend](https://intasend.com)
2. Get your API keys from the dashboard
3. Configure webhook endpoints for payment notifications
4. Test with sandbox environment first

### Supported Payment Methods
- **Mobile Money**: M-Pesa, Airtel Money, Telkom Pesa
- **Cards**: Visa, Mastercard, American Express
- **Bank Transfer**: Direct bank deposits

## 🎨 **Design Features**

### Color Scheme
- **Primary**: #8B4513 (Saddle Brown)
- **Secondary**: #D2691E (Chocolate)
- **Accent**: #FFD700 (Gold)
- **Success**: #228B22 (Forest Green)

### Typography
- **Font Family**: Inter (Google Fonts)
- **Icons**: Font Awesome 6.4.0

### Responsive Design
- Bootstrap 5 framework
- Mobile-first approach
- African-inspired visual elements

## 🔒 **Security Features**

- Password hashing with Werkzeug
- Flask-Login for session management
- CSRF protection
- Secure payment processing
- Data encryption in transit

## 📱 **Mobile Optimization**

- Responsive navigation
- Touch-friendly interfaces
- Optimized for Kenyan mobile users
- M-Pesa integration ready

## 🚀 **Deployment**

### Production Deployment
1. **Set up production server**
   ```bash
   # Install production dependencies
   pip install gunicorn
   
   # Run with Gunicorn
   gunicorn -w 4 -b 0.0.0.0:8000 app:app
   ```

2. **Configure web server (Nginx)**
   ```nginx
   server {
       listen 80;
       server_name your-domain.com;
       
       location / {
           proxy_pass http://127.0.0.1:8000;
           proxy_set_header Host $host;
           proxy_set_header X-Real-IP $remote_addr;
       }
   }
   ```

3. **Set up SSL certificate**
   ```bash
   # Using Let's Encrypt
   sudo certbot --nginx -d your-domain.com
   ```

### Environment Variables for Production
```env
FLASK_ENV=production
FLASK_DEBUG=False
DATABASE_URL=mysql://prod_user:prod_password@prod_host/wellness_db
```

## 🧪 **Testing**

### Run Tests
```bash
# Install testing dependencies
pip install pytest pytest-flask

# Run tests
pytest
```

### Manual Testing Checklist
- [ ] User registration and login
- [ ] Mood journal functionality
- [ ] Wellness assessment
- [ ] Service provider connections
- [ ] Payment flow (test mode)
- [ ] Responsive design on mobile
- [ ] Form validations
- [ ] Error handling

## 📊 **Monitoring & Analytics**

### Health Checks
- Database connectivity
- API endpoint responses
- Payment gateway status
- Error logging

### Performance Metrics
- Page load times
- API response times
- Database query performance
- User engagement metrics

## 🔄 **Updates & Maintenance**

### Regular Tasks
- Database backups
- Security updates
- Performance monitoring
- User feedback collection

### Version Control
- Feature branches for new development
- Pull request reviews
- Automated testing on commits
- Staging environment testing

## 📞 **Support & Contact**

For technical support or questions:
- **Email**: support@wellnesscheck.com
- **Phone**: +254 740 109 195
- **Office**: GreyPark Buildings, Eastern Bypass Rd, Utawala, Nairobi, Kenya

## 📄 **License**

This project is licensed under the MIT License - see the LICENSE file for details.

## 🤝 **Contributing**

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 🙏 **Acknowledgments**

- **Hugging Face**: For sentiment analysis API
- **Intasend**: For payment processing
- **Bootstrap**: For responsive framework
- **Font Awesome**: For icons
- **Kenyan Mental Health Community**: For inspiration and guidance

---

**Wellness Check** - Making mental health care accessible to all Kenyans 🇰🇪
