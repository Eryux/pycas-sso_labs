from flask import Flask
from flask import redirect, url_for, render_template
from flask import request, session, g

from werkzeug.exceptions import Forbidden

from pycas_sso.apps.flask.utils import proxy_ticket_required, get_backend
from .extensions import db, cas

from . import auth

# ---

# Create application
app = Flask(__name__)
app.secret_key = b'27eMozub48YbcmFPOhFZiFgTY8XWoRw5'

# Load configs
app.config.from_object('myapp.settings.AppConfig')

# Load SQLite DB
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///myapp.db"
app.config["SQLALCHEMY_TRACK_MODIFICATION"] = False
db.init_app(app)

# Load CAS extension
cas.init_app(app)

# Load auth blueprint
app.register_blueprint(auth.bp)

# ---

@app.route('/')
def homepage():
    """Render the public homepage."""
    return render_template('homepage.html')


@app.route('/protected')
def protected():
    """Render the protected page, redirecting unauthenticated users to CAS login."""
    if not auth.is_logged():
        return redirect(url_for('auth:cas.login', next = '/protected'))
    
    return render_template('protected.html')


@app.route('/proxy/ticket')
def proxy_ticket():
    """Request and return a CAS proxy ticket for the authenticated user."""
    if not auth.is_logged():
        raise Forbidden()

    # Fetch the user's stored PGT ID and exchange it for a proxy ticket
    pgt_id = auth.get_user_pgt(g.user)
    if pgt_id is not None:
        pt = get_backend().get_proxy_ticket(
            pgt_id,
            "http://localhost:8000/auth/cas/login"
        )

        return pt

    return ""


@app.route("/proxy/protected")
@proxy_ticket_required
def proxy_protected():
    """Return the username of the user authenticated via CAS proxy ticket."""
    return g.proxy_user.username


@app.route("/auth/error")
def login_error():
    """Render the authentication error page."""
    return render_template('error.html')