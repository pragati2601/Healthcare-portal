import os
from app import create_app, db
from app.models import Professional, Appointment

config_name = os.environ.get("FLASK_ENV", "development")

app = create_app(config_name)

@app.shell_context_processor
def make_shell_context():
    return {"db": db, "Professional": Professional, "Appointment": Appointment}


@app.cli.command()
def init_db():
    db.create_all()
    print("Database tables created successfully!")


@app.cli.command()
def seed_db():
    if Professional.query.first():
        print("Database already contains data. Skipping seed.")
        return

    prof = Professional(
        username="kverma",
        email="dr.kishlaya@pragatiHealthcare.com",
        first_name="Kishlaya",
        last_name="Verma",
        license_number="MD-2024-001",
        specialty="Cardiology",
        phone="+91 997-371-5588",
        bio="Board-certified cardiologist with 10+ years of experience in cardiovascular disease management and patient care.",
    )
    prof.set_password("password123")

    db.session.add(prof)
    db.session.commit()

    print("Sample data added successfully!")
    print(f"Username: kverma")
    print(f"Password: password123")


@app.errorhandler(404)
def not_found(error):
    return (
        """
    <div style="text-align: center; padding: 50px;">
        <h1>404 - Page Not Found</h1>
        <p>The page you're looking for doesn't exist.</p>
        <a href="/">Go Home</a>
    </div>
    """,
        404,
    )


@app.errorhandler(500)
def internal_server_error(error):
    return (
        """
    <div style="text-align: center; padding: 50px;">
        <h1>500 - Internal Server Error</h1>
        <p>Something went wrong on our end. Please try again later.</p>
        <a href="/">Go Home</a>
    </div>
    """,
        500,
    )


if __name__ == "__main__":
    print("\n" + "=" * 60)
    print("Healthcare Professional Portal")
    print("=" * 60)
    print(f"Environment: {config_name}")
    print(f'Database: {app.config["SQLALCHEMY_DATABASE_URI"]}')
    print(f"Debug Mode: {app.debug}")
    print("\nUseful commands:")
    print("flask init-db - Initialize database tables")
    print("flask seed-db - Seed database with sample data")
    print("flask shell - Open Python shell with app context")
    print(f"\nServer running at: http://127.0.0.1:5000")
    print("=" * 60 + "\n")

    app.run()
