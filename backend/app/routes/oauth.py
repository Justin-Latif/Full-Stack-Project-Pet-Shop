# app/routes/auth_oauth.py
from flask import Blueprint, redirect, request, url_for, session, current_app, jsonify
from authlib.integrations.flask_client import OAuth

oauth_bp = Blueprint("oauth", __name__)
oauth = OAuth()          # created once, initialised when blueprint attaches


@oauth_bp.record_once
def init(state):
    app = state.app
    oauth.init_app(app)   # binds OAuth to the Flask app

    # Dynamically register every provider from Config
    for name, meta in app.config["OAUTH2_PROVIDERS"].items():
        oauth.register(
            name=name,
            client_id=meta["client_id"],
            client_secret=meta["client_secret"],
            authorize_url=meta["authorize_url"],
            access_token_url=meta["token_url"],
            client_kwargs={"scope": " ".join(meta["scopes"])},
        )


# ----------  routes ----------
@oauth_bp.route("/<provider>/login")
def login(provider):
    client = oauth.create_client(provider)
    redirect_uri = url_for("oauth.auth_callback", provider=provider, _external=True)
    return client.authorize_redirect(redirect_uri)


@oauth_bp.route("/<provider>/callback")
def auth_callback(provider):
    client = oauth.create_client(provider)
    token = client.authorize_access_token()   # exchanges code for token
    meta   = current_app.config["OAUTH2_PROVIDERS"][provider]

    # → fetch profile
    resp = client.get(meta["userinfo"]["url"])
    resp.raise_for_status()
    email = meta["userinfo"]["email"](resp.json())

    # → look up or create user (SQLite) -------------------------
    import sqlite3, os
    DB_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "database.db")
    with sqlite3.connect(DB_PATH) as conn:
        cur = conn.cursor()
        cur.execute("SELECT id FROM users WHERE email = ?", (email,))
        row = cur.fetchone()
        if row is None:
            cur.execute("""
                INSERT INTO users (username, email) VALUES (?,?)
            """, (email.split("@")[0], email))
            user_id = cur.lastrowid
        else:
            user_id = row[0]

    FRONTEND = os.environ.get("FRONTEND_URL", "http://localhost:5173")

    session["user_id"] = user_id
    session["email"]   = email
    return redirect(f"{FRONTEND}/pets")
