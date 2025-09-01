# 🧪 Wellness Check - Testing Guide

## 🚀 Quick Start Testing

### Prerequisites
- Python 3.8 or higher
- MySQL 8.0 or higher
- Git

### Step 1: Setup Environment

1. **Clone and navigate to project**
   ```bash
   cd wellness-check
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   
   # Windows
   venv\Scripts\activate
   
   # macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r backend/requirements.txt
   ```

### Step 2: Database Setup

1. **Start MySQL service**
   ```bash
   # Windows (if using XAMPP/WAMP)
   # Start MySQL from your control panel
   
   # macOS
   brew services start mysql
   
   # Linux
   sudo systemctl start mysql
   ```

2. **Create database**
   ```sql
   CREATE DATABASE wellness_db;
   CREATE USER 'wellness_user'@'localhost' IDENTIFIED BY 'your_password';
   GRANT ALL PRIVILEGES ON wellness_db.* TO 'wellness_user'@'localhost';
   FLUSH PRIVILEGES;
   ```

3. **Configure environment**
   ```bash
   # Copy example environment file
   cp backend/env.example backend/.env
   
   # Edit the .env file with your database credentials
   DATABASE_URL=mysql://wellness_user:your_password@localhost/wellness_db
   ```

### Step 3: Run the Application

1. **Start the Flask app**
   ```bash
   python run.py
   ```

2. **Open your browser**
   Navigate to: `http://localhost:5000`

## 🧪 Testing Checklist

### ✅ Frontend Testing

#### 1. **Homepage Testing**
- [ ] **Hero Section**: Verify the main banner displays correctly
- [ ] **Navigation**: Test all navigation links work
- [ ] **Responsive Design**: Test on mobile, tablet, and desktop
- [ ] **Call-to-Action Buttons**: Verify "Get Started" and "Learn More" buttons work

#### 2. **About Page Testing**
- [ ] **Content Display**: Verify all text and images load
- [ ] **Team Section**: Check provider profiles display correctly
- [ ] **Contact Information**: Verify Kenyan contact details are correct
- [ ] **Responsive Layout**: Test on different screen sizes

#### 3. **Services Page Testing**
- [ ] **Service Cards**: Verify all service descriptions display
- [ ] **Icons**: Check Font Awesome icons load properly
- [ ] **Pricing Information**: Verify session rates are displayed
- [ ] **Contact Forms**: Test "Book Session" buttons

#### 4. **Providers Page Testing**
- [ ] **Provider Profiles**: Verify all Kenyan providers are listed
- [ ] **Contact Information**: Check email and phone links work
- [ ] **Specializations**: Verify provider expertise areas
- [ ] **Images**: Check provider photos load (placeholders)

#### 5. **Pricing Page Testing**
- [ ] **Payment Plans**: Verify all three plans display correctly
- [ ] **Pricing Modal**: Test payment modal opens
- [ ] **Intasend Integration**: Verify payment method options
- [ ] **Form Validation**: Test payment form validation

#### 6. **Contact Page Testing**
- [ ] **Contact Form**: Submit test message
- [ ] **Form Validation**: Test required fields
- [ ] **Location Information**: Verify Kenyan address
- [ ] **FAQ Section**: Test accordion functionality

### ✅ Backend Testing

#### 1. **User Authentication**
- [ ] **Registration**: Create a new user account
- [ ] **Login**: Test user login functionality
- [ ] **Logout**: Verify logout works
- [ ] **Password Security**: Check password hashing

#### 2. **Mood Journal Feature**
- [ ] **Journal Entry**: Write a test entry
- [ ] **AI Analysis**: Verify sentiment analysis works
- [ ] **Data Storage**: Check entries save to database
- [ ] **Charts**: Verify mood trends display

#### 3. **Wellness Assessment**
- [ ] **Assessment Flow**: Complete the questionnaire
- [ ] **Scoring System**: Verify assessment scoring
- [ ] **Provider Matching**: Check provider recommendations
- [ ] **Results Display**: Verify results page

#### 4. **Database Operations**
- [ ] **User Creation**: Verify users save to database
- [ ] **Mood Entries**: Check mood data persistence
- **Service Requests**: Test provider connection requests
- [ ] **Data Retrieval**: Verify data loads correctly

### ✅ Payment Integration Testing

#### 1. **Intasend Integration**
- [ ] **Payment Modal**: Test payment form opens
- [ ] **Form Validation**: Verify required fields
- [ ] **Payment Methods**: Check M-Pesa, Airtel Money options
- [ ] **Error Handling**: Test invalid payment scenarios

#### 2. **Mobile Money Testing**
- [ ] **M-Pesa Integration**: Test M-Pesa payment flow
- [ ] **Airtel Money**: Verify Airtel Money integration
- [ ] **Payment Confirmation**: Check success/error messages
- [ ] **Transaction Logging**: Verify payment records

### ✅ Cross-Browser Testing

#### 1. **Desktop Browsers**
- [ ] **Chrome**: Test all features
- [ ] **Firefox**: Verify compatibility
- [ ] **Safari**: Check functionality
- [ ] **Edge**: Test Microsoft Edge

#### 2. **Mobile Browsers**
- [ ] **Mobile Chrome**: Test responsive design
- [ ] **Mobile Safari**: Verify iOS compatibility
- [ ] **Samsung Internet**: Check Android browsers
- [ ] **Touch Interactions**: Test mobile gestures

### ✅ Performance Testing

#### 1. **Page Load Speed**
- [ ] **Homepage**: Should load under 3 seconds
- [ ] **Images**: Verify optimized image loading
- [ ] **CSS/JS**: Check minified assets
- [ ] **Database Queries**: Monitor query performance

#### 2. **Mobile Performance**
- [ ] **3G Network**: Test on slow connections
- [ ] **Battery Usage**: Monitor mobile battery impact
- [ ] **Memory Usage**: Check memory consumption
- [ ] **Offline Functionality**: Test offline behavior

## 🐛 Common Issues & Solutions

### Database Connection Issues
```bash
# Error: Can't connect to MySQL
# Solution: Check MySQL service is running
sudo systemctl status mysql

# Error: Access denied
# Solution: Verify database credentials in .env file
```

### Flask Import Errors
```bash
# Error: Module not found
# Solution: Ensure you're in the correct directory
cd wellness-check
python run.py
```

### Static Files Not Loading
```bash
# Error: CSS/JS files not found
# Solution: Check file paths in templates
# Verify static folder structure is correct
```

### Payment Integration Issues
```bash
# Error: Intasend API not working
# Solution: Check API keys in environment variables
# Verify network connectivity
```

## 📱 Mobile Testing

### Android Testing
1. **Enable Developer Options**
2. **Enable USB Debugging**
3. **Connect device to computer**
4. **Test responsive design**
5. **Verify touch interactions**

### iOS Testing
1. **Use Safari Developer Tools**
2. **Test on different iPhone models**
3. **Verify iOS-specific features**
4. **Check Safari compatibility**

## 🔧 Debugging Tools

### Browser Developer Tools
- **Chrome DevTools**: Network, Console, Elements
- **Firefox Developer Tools**: Inspector, Console, Network
- **Safari Web Inspector**: Elements, Console, Network

### Flask Debug Mode
```python
# Enable debug mode in run.py
app.run(debug=True)
```

### Database Debugging
```python
# Add to app.py for SQL query logging
app.config['SQLALCHEMY_ECHO'] = True
```

## 📊 Testing Metrics

### Performance Benchmarks
- **Page Load Time**: < 3 seconds
- **Time to Interactive**: < 5 seconds
- **Mobile Performance**: > 80/100 (Lighthouse)
- **Accessibility Score**: > 90/100

### User Experience Metrics
- **Navigation Success Rate**: > 95%
- **Form Completion Rate**: > 90%
- **Payment Success Rate**: > 98%
- **Mobile Usability**: > 85%

## 🚀 Deployment Testing

### Production Checklist
- [ ] **Environment Variables**: Set production values
- [ ] **Database**: Configure production database
- [ ] **SSL Certificate**: Enable HTTPS
- [ ] **Domain Configuration**: Set up custom domain
- [ ] **Monitoring**: Enable error tracking
- [ ] **Backup**: Configure database backups

### Load Testing
```bash
# Install load testing tool
pip install locust

# Run load test
locust -f load_test.py
```

## 📞 Support & Troubleshooting

### Getting Help
- **Documentation**: Check README.md and SETUP.md
- **Issues**: Create GitHub issue with detailed description
- **Community**: Join our developer community

### Common Commands
```bash
# Start the application
python run.py

# Install dependencies
pip install -r backend/requirements.txt

# Database migration
flask db upgrade

# Run tests
python -m pytest tests/
```

---

**Happy Testing! 🎉**

Remember to test thoroughly before deploying to production. The Wellness Check platform is designed to help people, so reliability is crucial.
