from app import db
from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash


class Professional(db.Model):
    __tablename__ = "professionals"

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False, index=True)
    email = db.Column(db.String(120), unique=True, nullable=False, index=True)
    password_hash = db.Column(db.String(255), nullable=False)

    first_name = db.Column(db.String(120), nullable=False)
    last_name = db.Column(db.String(120), nullable=False)
    license_number = db.Column(db.String(50), unique=True, nullable=False)
    specialty = db.Column(db.String(120), nullable=False)
    bio = db.Column(db.Text)
    phone = db.Column(db.String(20))

    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(
        db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow
    )

    appointments = db.relationship(
        "Appointment", backref="professional", lazy=True, cascade="all, delete-orphan"
    )

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

    def to_dict(self):
        return {
            "id": self.id,
            "username": self.username,
            "email": self.email,
            "first_name": self.first_name,
            "last_name": self.last_name,
            "specialty": self.specialty,
            "license_number": self.license_number,
            "phone": self.phone,
            "bio": self.bio,
            "created_at": self.created_at.isoformat(),
        }

    def __repr__(self):
        return f"<Professional {self.username}>"


class Appointment(db.Model):
    __tablename__ = "appointments"

    STATUS_SCHEDULED = "scheduled"
    STATUS_COMPLETED = "completed"
    STATUS_CANCELLED = "cancelled"
    STATUSES = [STATUS_SCHEDULED, STATUS_COMPLETED, STATUS_CANCELLED]

    TYPE_CONSULTATION = "consultation"
    TYPE_FOLLOW_UP = "follow_up"
    TYPE_EMERGENCY = "emergency"
    TYPES = [TYPE_CONSULTATION, TYPE_FOLLOW_UP, TYPE_EMERGENCY]

    id = db.Column(db.Integer, primary_key=True)
    professional_id = db.Column(
        db.Integer, db.ForeignKey("professionals.id"), nullable=False, index=True
    )

    patient_name = db.Column(db.String(120), nullable=False)
    patient_email = db.Column(db.String(120), nullable=False)
    patient_phone = db.Column(db.String(20), nullable=False)

    appointment_type = db.Column(
        db.String(20), default=TYPE_CONSULTATION, nullable=False
    )
    status = db.Column(
        db.String(20), default=STATUS_SCHEDULED, nullable=False, index=True
    )

    appointment_datetime = db.Column(db.DateTime, nullable=False, index=True)
    duration_minutes = db.Column(db.Integer, default=30)

    notes = db.Column(db.Text)

    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(
        db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow
    )

    def to_dict(self):
        return {
            "id": self.id,
            "professional_id": self.professional_id,
            "patient_name": self.patient_name,
            "patient_email": self.patient_email,
            "patient_phone": self.patient_phone,
            "appointment_type": self.appointment_type,
            "status": self.status,
            "appointment_datetime": self.appointment_datetime.isoformat(),
            "duration_minutes": self.duration_minutes,
            "notes": self.notes,
            "created_at": self.created_at.isoformat(),
        }

    def __repr__(self):
        return f"<Appointment {self.patient_name} - {self.appointment_datetime}>"
