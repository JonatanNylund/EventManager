import json
from my_server import app
from my_server.dbhandler import set_querey, get_querey, create_connection
from my_server.config import Config
from my_server.utils import logged_in, is_admin
from authlib.integrations.flask_client import OAuth
from flask_mailman import EmailMessage
from flask import (
    Flask,
    render_template,
    request,
    session,
    redirect,
    url_for,
    flash,
    abort,
)


#-- GOOGLE OAUTH SETUP ---
oauth = OAuth(app)
google = oauth.register(
    name='google',
    client_id=app.config['GOOGLE_CLIENT_ID'],
    client_secret=app.config['GOOGLE_CLIENT_SECRET'],
    access_token_url='https://oauth2.googleapis.com/token',
    access_token_params=None,
    authorize_url='https://accounts.google.com/o/oauth2/auth',
    authorize_params=None,
    api_base_url='https://www.googleapis.com/oauth2/v1/',
    userinfo_endpoint='https://www.googleapis.com/oauth2/v1/userinfo',
    server_metadata_url='https://accounts.google.com/.well-known/openid-configuration',
    client_kwargs={'scope': 'openid email profile'}
)


@app.route("/")
def index():
    if logged_in():
        return redirect(url_for("dash"))
    else:
        return render_template("index.html", title="Event Manager")


@app.route("/login")
def login():
    redirect_uri = url_for('auth', _external=True)
    return google.authorize_redirect(redirect_uri)

@app.route('/auth/callback')
def auth():
    token = google.authorize_access_token()
    user_info = token['userinfo']
    
    google_id = user_info['sub']
    email = user_info['email']
    name = user_info['name']
    picture = user_info['picture']
    
    row = get_querey('SELECT id FROM users WHERE GUID = ?', [google_id])

    if row:
        user_id = row[0][0]
        print(user_id)
    else:  
        set_querey(
            'INSERT INTO users (GUID, email, name, profile_picture, role) VALUES (?, ?, ?, ?, ?)',
              [google_id, email, name, picture, 3]
        )
        user_id = create_connection().cursor().lastrowid
    # session['user'] = get_querey("SELECT * FROM users WHERE id = ?", [user_id])[0]
    print(get_querey("SELECT * FROM users WHERE id = ?", [user_id]))
    user = get_querey("SELECT * FROM users WHERE id = ?", [user_id])[0]
    session['user'] = {
        'id' : user[0],
        'name' : user[2],
        'role' : user[4],
        "pfp" : user[5]
    }
    session['logged_in'] = True
    return redirect(url_for('dash'))


@app.route("/dash")
def dash():
    return render_template("dashboard.html", title="Dashboard")