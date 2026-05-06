"""
WSGI Entry Point for Production Deployment
Usage with uWSGI:
    uwsgi --http :8000 --wsgi-file wsgi.py --callable app --processes 4 --threads 2
"""

import os
from app import create_app

config_name = os.environ.get("FLASK_ENV", "production")

app = create_app(config_name)

if __name__ == "__main__":
    app.run()
