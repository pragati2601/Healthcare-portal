# Healthcare Professional Portal

A modern, professional web application for healthcare professionals to manage patient appointments and maintain their professional profiles.

## 🎯 Features

### Core Functionality
- **Professional Authentication**: Secure user registration and login system
- **Profile Management**: Edit and maintain professional information
- **Appointment Scheduling**: Create, edit, and delete patient appointments
- **Appointment Management**: Filter and sort appointments by status and date
- **Dashboard**: Quick overview of professional activity and statistics

### Technical Stack
- **Backend**: Flask (Python web framework)
- **Database**: SQLite with SQLAlchemy ORM
- **Frontend**: Jinja2 templates with Bootstrap 5 CSS
- **Security**: Password hashing with Werkzeug

## 📁 Project Structure

```
Healthcare portal/
├── app/
│   ├── __init__.py              # Application factory
│   ├── models.py                # Database models (Professional, Appointment)
│   ├── routes.py                # Application routes and blueprints
│   ├── templates/
│   │   ├── base.html            # Base template with navigation
│   │   ├── index.html           # Home page
│   │   ├── login.html           # Login page
│   │   ├── register.html        # Registration page
│   │   ├── dashboard.html       # Professional dashboard
│   │   ├── profile.html         # Profile management
│   │   ├── appointments.html    # Appointments list
│   │   ├── schedule.html        # Schedule new appointment
│   │   └── edit_appointment.html # Edit appointment
│   └── static/
│       └── style.css            # Custom CSS styles
├── config.py                    # Application configuration
├── run.py                       # Entry point / development server
├── requirements.txt             # Python dependencies
├── site.db                      # SQLite database (auto-created)
└── README.md                    # This file
```

## 🚀 Getting Started

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)
- Virtual environment (recommended)

### Installation

1. **Clone or navigate to the project directory**
   ```bash
   cd "/path/to/Healthcare portal"
   ```

2. **Create a virtual environment** (recommended)
   ```bash
   python -m venv venv
   ```

3. **Activate the virtual environment**
   - On Linux/Mac:
     ```bash
     source venv/bin/activate
     ```
   - On Windows:
     ```bash
     venv\Scripts\activate
     ```

4. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

### Running the Application

1. **Initialize the database** (first time only)
   ```bash
   flask init-db
   ```

2. **Seed sample data** (optional)
   ```bash
   flask seed-db
   ```
   This creates a demo account:
   - **Username**: drhansen
   - **Password**: password123

3. **Start the development server**
   ```bash
   python run.py
   ```

4. **Open your browser**
   Navigate to `http://127.0.0.1:5000`

## 📋 User Guide

### Registration
1. Click "Register" on the home page
2. Fill in your professional information
3. Choose your specialty
4. Set a secure password
5. Submit to create your account

### Login
1. Enter your username and password
2. Click "Login"
3. You'll be directed to your dashboard

### Dashboard
- View your appointment statistics
- See upcoming appointments
- Access quick actions
- Manage your profile

### Scheduling Appointments
1. Click "Schedule New Appointment"
2. Enter patient information
3. Select appointment type and duration
4. Choose date and time
5. Add notes (optional)
6. Submit to schedule

### Managing Appointments
- View all appointments with filtering options
- Sort by date (upcoming/recent)
- Filter by status (scheduled/completed/cancelled)
- Edit appointment details
- Delete appointments if needed

### Profile Management
- Update personal information
- Add/edit professional bio
- View account information
- See appointment history

## 🗄️ Database Schema

### Professional Table
```
id (Primary Key)
username (Unique, Indexed)
email (Unique, Indexed)
password_hash
first_name
last_name
license_number (Unique)
specialty
bio
phone
created_at
updated_at
```

### Appointment Table
```
id (Primary Key)
professional_id (Foreign Key, Indexed)
patient_name
patient_email
patient_phone
appointment_type (consultation, follow_up, emergency)
status (scheduled, completed, cancelled)
appointment_datetime (Indexed)
duration_minutes
notes
created_at
updated_at
```

## 🛠️ Configuration

### Environment Variables
- `FLASK_ENV`: Set to `development` or `production`
- `SECRET_KEY`: Secret key for session management (auto-generated in dev)
- `DATABASE_URL`: Database connection string (defaults to SQLite)

### Configuration Files
- `config.py`: Contains all configuration settings
- Supports development, production, and testing configurations

## 🔐 Security Features

- **Password Hashing**: Passwords hashed using Werkzeug's security functions
- **Session Management**: Secure session cookies
- **CSRF Protection**: Enabled by default
- **SQL Injection Prevention**: SQLAlchemy parameterized queries
- **Input Validation**: Server-side validation on all forms

## 📱 Responsive Design

- Mobile-friendly interface
- Bootstrap 5 responsive grid
- Touch-friendly buttons and forms
- Optimized for all screen sizes

## 🎨 Customization

### Changing Colors
Edit `app/static/style.css` to modify the color scheme:
```css
:root {
    --primary: #0d6efd;
    --secondary: #6c757d;
    /* ... other colors */
}
```

### Adding Specialties
In `register.html`, add options to the specialty select:
```html
<option value="Your Specialty">Your Specialty</option>
```

### Modifying Templates
All templates are in `app/templates/` using Jinja2 syntax:
- `base.html`: Navigation and layout
- Individual pages extend this base template

## 🧪 Flask Shell Commands

```bash
# Open Python shell with app context
flask shell

# Initialize database
flask init-db

# Seed with sample data
flask seed-db
```

Within the shell, you can interact with the database:
```python
# Query professionals
Professional.query.all()

# Query appointments
Appointment.query.filter_by(professional_id=1).all()

# Create appointment
app = db.create_app()
prof = Professional.query.first()
```

## 📈 Future Enhancements

Potential features for future versions:
- Email notifications for appointments
- File upload for patient records
- Appointment reminders
- Patient messaging system
- Availability calendar
- Multi-timezone support
- Export appointments to calendar apps
- API authentication for mobile apps
- Advanced reporting and analytics
- Admin panel for system management

## 🚀 Deployment

### For Production
1. Update `SECRET_KEY` in `config.py`
2. Change `DATABASE_URL` to production database
3. Set `FLASK_ENV=production`
4. Use a production WSGI server:

```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:8000 "app:create_app()"
```

### Database Migration (if extending schema)
For schema changes, consider using Flask-Migrate:
```bash
pip install Flask-Migrate
```

## 📝 License

This project is provided as-is for demonstration and POC purposes.

## 🤝 Support

For issues or questions:
1. Check the project structure and configuration
2. Review the database schema
3. Verify all dependencies are installed
4. Check Flask logs for error messages

## 📞 Contact

For healthcare portal inquiries, contact your system administrator.

---

**Version**: 1.0.0 (POC)  
**Last Updated**: 2024  
**Status**: Production Ready (Basic Features)
