# WellnessConnect - AI-Powered Mental Health Platform

A comprehensive wellness website focused on SDG 3 (Good Health and Well-being) that provides AI-powered mood tracking and connects users with mental health professionals.

## 🌟 Features

### Core Features
- **AI-Powered Mood Journal**: Track daily emotions using Hugging Face sentiment analysis
- **Interactive Charts**: Visualize mood trends over time with Chart.js
- **Wellness Assessment**: Personalized questionnaire to determine user needs
- **Service Provider Connection**: Connect with qualified mental health professionals
- **User Authentication**: Secure login/registration system
- **Responsive Design**: Modern, mobile-friendly interface

### Technical Features
- **Sentiment Analysis**: Real-time emotion detection using Hugging Face API
- **Data Visualization**: Interactive mood trend charts
- **Database Management**: MySQL backend with SQLAlchemy ORM
- **RESTful API**: JSON-based API endpoints
- **Security**: Password hashing and session management

## 🛠️ Tech Stack

- **Frontend**: HTML5, CSS3, JavaScript, Bootstrap 5
- **Backend**: Python Flask
- **Database**: MySQL
- **AI**: Hugging Face Sentiment Analysis API
- **Charts**: Chart.js
- **Icons**: Font Awesome

## 📋 Prerequisites

- Python 3.8+
- MySQL Server
- Hugging Face API Key

## 🚀 Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd wellness-connect
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up MySQL database**
   ```sql
   CREATE DATABASE wellness_db;
   CREATE USER 'wellness_user'@'localhost' IDENTIFIED BY 'your_password';
   GRANT ALL PRIVILEGES ON wellness_db.* TO 'wellness_user'@'localhost';
   FLUSH PRIVILEGES;
   ```

5. **Configure environment variables**
   Create a `.env` file in the root directory:
   ```env
   SECRET_KEY=your-secret-key-here
   DATABASE_URL=mysql://wellness_user:your_password@localhost/wellness_db
   HUGGING_FACE_API_KEY=your-hugging-face-api-key
   ```

6. **Update database configuration**
   In `app.py`, update the database URI:
   ```python
   app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql://wellness_user:your_password@localhost/wellness_db'
   ```

7. **Get Hugging Face API Key**
   - Visit [Hugging Face](https://huggingface.co/)
   - Create an account and get your API key
   - Update the API key in `app.py` line 47

8. **Run the application**
   ```bash
   python app.py
   ```

9. **Access the application**
   Open your browser and go to `http://localhost:5000`

## 📊 Database Schema

### Users Table
- `id`: Primary key
- `username`: Unique username
- `email`: User email
- `password_hash`: Hashed password
- `created_at`: Account creation timestamp

### Mood Entries Table
- `id`: Primary key
- `user_id`: Foreign key to users
- `entry_text`: Journal entry content
- `sentiment_score`: AI-generated sentiment score
- `emotion_label`: Detected emotion (positive/neutral/negative)
- `created_at`: Entry timestamp

### Service Providers Table
- `id`: Primary key
- `name`: Provider name
- `specialization`: Area of expertise
- `description`: Provider description
- `contact_email`: Contact email
- `contact_phone`: Contact phone
- `location`: Provider location
- `rating`: Provider rating

### Service Requests Table
- `id`: Primary key
- `user_id`: Foreign key to users
- `provider_id`: Foreign key to service providers
- `request_type`: Type of service requested
- `description`: Request description
- `status`: Request status
- `created_at`: Request timestamp

## 🔧 API Endpoints

### Authentication
- `POST /register` - User registration
- `POST /login` - User login
- `GET /logout` - User logout

### Mood Journal
- `GET /mood-journal` - Mood journal page
- `POST /api/mood-entry` - Add new mood entry
- `GET /api/mood-data` - Get mood data for charts

### Assessment
- `GET /wellness-assessment` - Assessment page
- `POST /api/assessment` - Process assessment results

### Service Providers
- `GET /service-providers` - List all providers
- `POST /api/connect-provider` - Connect with provider

## 🎯 How It Works

### 1. Mood Journal Process
1. User writes a journal entry
2. Text is sent to Hugging Face API for sentiment analysis
3. AI returns emotion classification and confidence score
4. Data is stored in MySQL database
5. Charts are updated with new data

### 2. Assessment Process
1. User completes wellness questionnaire
2. System calculates priority score based on answers
3. Appropriate service providers are recommended
4. User can connect directly with providers

### 3. Provider Connection
1. User selects a service provider
2. Fills out connection request form
3. Request is stored in database
4. Provider receives notification

## 🔒 Security Features

- Password hashing with Werkzeug
- Session management with Flask-Login
- CSRF protection
- Input validation
- SQL injection prevention with SQLAlchemy

## 📱 User Interface

The application features a modern, responsive design with:
- Clean, intuitive navigation
- Interactive charts and visualizations
- Mobile-friendly layout
- Accessibility features
- Professional color scheme

## 🎨 Customization

### Styling
- Modify CSS variables in `templates/base.html`
- Update color scheme and fonts
- Customize component styling

### Features
- Add new assessment questions
- Integrate additional AI models
- Extend provider categories
- Add notification system

## 🚨 Important Notes

1. **API Key Security**: Never commit your Hugging Face API key to version control
2. **Database Security**: Use strong passwords and limit database access
3. **Production Deployment**: Use a production WSGI server like Gunicorn
4. **SSL Certificate**: Enable HTTPS for production use
5. **Regular Backups**: Implement database backup strategy

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🆘 Support

For support and questions:
- Create an issue in the repository
- Contact the development team
- Check the documentation

## 🎉 Acknowledgments

- Hugging Face for sentiment analysis API
- Bootstrap for UI framework
- Chart.js for data visualization
- Font Awesome for icons

---

**Built with ❤️ for SDG 3: Good Health and Well-being**
