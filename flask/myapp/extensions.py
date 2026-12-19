from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

# ---

from pycas_sso.apps.flask.extension import CASAuthentication

cas = CASAuthentication()