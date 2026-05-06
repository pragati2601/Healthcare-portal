from flask import Blueprint, render_template, redirect, url_for, session, request, flash
from datetime import datetime, timedelta
from app import db
from app.models import Professional, Appointment

main_bp = Blueprint("main", __name__)
auth_bp = Blueprint("auth", __name__)
appointments_bp = Blueprint("appointments", __name__)

def get_current_professional():
    user_id = session.get("professional_id")
    if user_id:
        return Professional.query.get(user_id)
    return None


def check_login_required(func):
    def wrapper(*args, **kwargs):
        if "professional_id" not in session:
            flash("Please log in first.", "warning")
            return redirect(url_for("auth.login"))
        return func(*args, **kwargs)

    wrapper.__name__ = func.__name__
    return wrapper

@main_bp.route("/")
def index():
    professional = get_current_professional()
    upcoming_appointments = []

    if professional:
        upcoming_appointments = (
            Appointment.query.filter(
                Appointment.professional_id == professional.id,
                Appointment.appointment_datetime >= datetime.utcnow(),
                Appointment.status == Appointment.STATUS_SCHEDULED,
            )
            .order_by(Appointment.appointment_datetime)
            .limit(5)
            .all()
        )

    return render_template(
        "index.html", professional=professional, upcoming=upcoming_appointments
    )


@main_bp.route("/dashboard")
def dashboard():
    professional = get_current_professional()
    if not professional:
        flash("Please log in first.", "warning")
        return redirect(url_for("auth.login"))

    total_appointments = Appointment.query.filter_by(
        professional_id=professional.id
    ).count()
    completed_appointments = Appointment.query.filter_by(
        professional_id=professional.id, status=Appointment.STATUS_COMPLETED
    ).count()
    upcoming_count = Appointment.query.filter(
        Appointment.professional_id == professional.id,
        Appointment.appointment_datetime >= datetime.utcnow(),
        Appointment.status == Appointment.STATUS_SCHEDULED,
    ).count()

    upcoming_appointments = (
        Appointment.query.filter(
            Appointment.professional_id == professional.id,
            Appointment.status == Appointment.STATUS_SCHEDULED,
        )
        .order_by(Appointment.appointment_datetime)
        .limit(10)
        .all()
    )

    return render_template(
        "dashboard.html",
        professional=professional,
        total_appointments=total_appointments,
        completed_appointments=completed_appointments,
        upcoming_count=upcoming_count,
        upcoming_appointments=upcoming_appointments,
    )


@main_bp.route("/profile", methods=["GET", "POST"])
def profile():
    """Professional profile page"""
    professional = get_current_professional()
    if not professional:
        flash("Please log in first.", "warning")
        return redirect(url_for("auth.login"))

    if request.method == "POST":
        professional.first_name = request.form.get(
            "first_name", professional.first_name
        )
        professional.last_name = request.form.get("last_name", professional.last_name)
        professional.phone = request.form.get("phone", professional.phone)
        professional.bio = request.form.get("bio", professional.bio)
        professional.specialty = request.form.get("specialty", professional.specialty)

        db.session.commit()
        flash("Profile updated successfully!", "success")
        return redirect(url_for("main.profile"))

    return render_template("profile.html", professional=professional)

@auth_bp.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        email = request.form.get("email", "").strip()
        password = request.form.get("password", "")
        confirm_password = request.form.get("confirm_password", "")
        first_name = request.form.get("first_name", "").strip()
        last_name = request.form.get("last_name", "").strip()
        license_number = request.form.get("license_number", "").strip()
        specialty = request.form.get("specialty", "").strip()

        if not all(
            [
                username,
                email,
                password,
                first_name,
                last_name,
                license_number,
                specialty,
            ]
        ):
            flash("All fields are required.", "danger")
            return render_template("register.html")

        if password != confirm_password:
            flash("Passwords do not match.", "danger")
            return render_template("register.html")

        if len(password) < 6:
            flash("Password must be at least 6 characters long.", "danger")
            return render_template("register.html")

        if Professional.query.filter_by(username=username).first():
            flash("Username already exists.", "danger")
            return render_template("register.html")

        if Professional.query.filter_by(email=email).first():
            flash("Email already registered.", "danger")
            return render_template("register.html")

        if Professional.query.filter_by(license_number=license_number).first():
            flash("License number already registered.", "danger")
            return render_template("register.html")

        professional = Professional(
            username=username,
            email=email,
            first_name=first_name,
            last_name=last_name,
            license_number=license_number,
            specialty=specialty,
        )
        professional.set_password(password)

        db.session.add(professional)
        db.session.commit()

        flash("Registration successful! Please log in.", "success")
        return redirect(url_for("auth.login"))

    return render_template("register.html")


@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    """Login professional"""
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")

        professional = Professional.query.filter_by(username=username).first()

        if professional and professional.check_password(password):
            session["professional_id"] = professional.id
            flash(f"Welcome back, {professional.first_name}!", "success")
            return redirect(url_for("main.dashboard"))

        flash("Invalid username or password.", "danger")
        return render_template("login.html")

    return render_template("login.html")


@auth_bp.route("/logout")
def logout():
    """Logout professional"""
    session.clear()
    flash("You have been logged out.", "info")
    return redirect(url_for("main.index"))

@appointments_bp.route("/")
def list_appointments():
    """List all appointments for logged-in professional"""
    professional = get_current_professional()
    if not professional:
        flash("Please log in first.", "warning")
        return redirect(url_for("auth.login"))

    status_filter = request.args.get("status", "scheduled")
    sort_by = request.args.get("sort", "upcoming")

    query = Appointment.query.filter_by(professional_id=professional.id)

    if status_filter in Appointment.STATUSES:
        query = query.filter_by(status=status_filter)

    if sort_by == "upcoming":
        query = query.order_by(Appointment.appointment_datetime.asc())
    elif sort_by == "recent":
        query = query.order_by(Appointment.created_at.desc())

    appointments = query.all()

    return render_template(
        "appointments.html",
        appointments=appointments,
        status_filter=status_filter,
        sort_by=sort_by,
    )


@appointments_bp.route("/schedule", methods=["GET", "POST"])
def schedule_appointment():
    """Schedule new appointment"""
    professional = get_current_professional()
    if not professional:
        flash("Please log in first.", "warning")
        return redirect(url_for("auth.login"))

    if request.method == "POST":
        patient_name = request.form.get("patient_name", "").strip()
        patient_email = request.form.get("patient_email", "").strip()
        patient_phone = request.form.get("patient_phone", "").strip()
        appointment_type = request.form.get(
            "appointment_type", Appointment.TYPE_CONSULTATION
        )
        appointment_date = request.form.get("appointment_date", "")
        appointment_time = request.form.get("appointment_time", "")
        duration = int(request.form.get("duration_minutes", 30))
        notes = request.form.get("notes", "").strip()

        if not all(
            [
                patient_name,
                patient_email,
                patient_phone,
                appointment_date,
                appointment_time,
            ]
        ):
            flash("All required fields must be filled.", "danger")
            return render_template("schedule.html", professional=professional)

        try:
            appointment_datetime = datetime.strptime(
                f"{appointment_date} {appointment_time}", "%Y-%m-%d %H:%M"
            )
        except ValueError:
            flash("Invalid date or time format.", "danger")
            return render_template("schedule.html", professional=professional)

        if appointment_datetime <= datetime.utcnow():
            flash("Appointment must be in the future.", "danger")
            return render_template("schedule.html", professional=professional)

        appointment = Appointment(
            professional_id=professional.id,
            patient_name=patient_name,
            patient_email=patient_email,
            patient_phone=patient_phone,
            appointment_type=appointment_type,
            appointment_datetime=appointment_datetime,
            duration_minutes=duration,
            notes=notes,
        )

        db.session.add(appointment)
        db.session.commit()

        flash("Appointment scheduled successfully!", "success")
        return redirect(url_for("appointments.list_appointments"))

    return render_template("schedule.html", professional=professional)


@appointments_bp.route("/<int:appointment_id>/edit", methods=["GET", "POST"])
def edit_appointment(appointment_id):
    """Edit appointment"""
    professional = get_current_professional()
    if not professional:
        flash("Please log in first.", "warning")
        return redirect(url_for("auth.login"))

    appointment = Appointment.query.get_or_404(appointment_id)

    if appointment.professional_id != professional.id:
        flash("You do not have permission to edit this appointment.", "danger")
        return redirect(url_for("appointments.list_appointments"))

    if request.method == "POST":
        appointment.patient_name = request.form.get(
            "patient_name", appointment.patient_name
        )
        appointment.patient_email = request.form.get(
            "patient_email", appointment.patient_email
        )
        appointment.patient_phone = request.form.get(
            "patient_phone", appointment.patient_phone
        )
        appointment.appointment_type = request.form.get(
            "appointment_type", appointment.appointment_type
        )
        appointment.status = request.form.get("status", appointment.status)
        appointment.notes = request.form.get("notes", appointment.notes)

        db.session.commit()
        flash("Appointment updated successfully!", "success")
        return redirect(url_for("appointments.list_appointments"))

    return render_template("edit_appointment.html", appointment=appointment)


@appointments_bp.route("/<int:appointment_id>/delete", methods=["POST"])
def delete_appointment(appointment_id):
    """Delete appointment"""
    professional = get_current_professional()
    if not professional:
        flash("Please log in first.", "warning")
        return redirect(url_for("auth.login"))

    appointment = Appointment.query.get_or_404(appointment_id)

    if appointment.professional_id != professional.id:
        flash("You do not have permission to delete this appointment.", "danger")
        return redirect(url_for("appointments.list_appointments"))

    db.session.delete(appointment)
    db.session.commit()

    flash("Appointment deleted successfully.", "success")
    return redirect(url_for("appointments.list_appointments"))
