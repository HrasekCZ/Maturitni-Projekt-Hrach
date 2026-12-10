import os
from pathlib import Path

from flask import (
    Flask,
    flash,
    redirect,
    render_template,
    request,
    session,
    url_for,
)
from werkzeug.security import check_password_hash, generate_password_hash

from current_player import clear_current_player, set_current_player
from database import create_user, get_top_scores, get_user_by_name

WEB_DIRECTORY = Path(__file__).resolve().parent.parent / "web"
app = Flask(
    __name__,
    template_folder=str(WEB_DIRECTORY),
    static_folder=str(WEB_DIRECTORY / "static"),
)
app.config["SECRET_KEY"] = os.environ.get("FLASK_SECRET_KEY")
if not app.config["SECRET_KEY"]:
    raise RuntimeError("Nastav proměnnou prostředí FLASK_SECRET_KEY.")


@app.route("/")
def home():
    """Zobrazí úvodní stránku hry."""
    return render_template("index.html")


@app.route("/diagramy")
def diagrams():
    """Zobrazí stránku s návrhem databáze."""
    return render_template("diagramy.html")


@app.route("/pravidla")
def rules():
    """Zobrazí pravidla hry."""
    return render_template("pravidla.html")


@app.route("/leaderboard")
def leaderboard():
    """Zobrazí nejlepší skóre načtená z databáze."""
    scores = get_top_scores()
    return render_template("leaderboard.html", scores=scores)


@app.route("/register", methods=["GET", "POST"])
def register():
    """Zpracuje registraci a uloží pouze hash hesla."""
    if request.method == "POST":
        name = request.form.get("jmeno", "").strip()
        password = request.form.get("heslo", "")

        if not name or len(name) > 50:
            flash("Jméno musí mít 1 až 50 znaků.", "error")
            return render_template("register.html")
        if len(password) < 8:
            flash("Heslo musí mít alespoň 8 znaků.", "error")
            return render_template("register.html")

        password_hash = generate_password_hash(password)
        if not create_user(name, password_hash):
            flash("Toto jméno už je obsazené.", "error")
            return render_template("register.html")

        flash("Registrace proběhla. Nyní se můžeš přihlásit.", "success")
        return redirect(url_for("login"))

    return render_template("register.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    """Ověří přihlašovací údaje a uloží uživatele do session."""
    if request.method == "POST":
        name = request.form.get("jmeno", "").strip()
        password = request.form.get("heslo", "")
        user = get_user_by_name(name)

        if user and check_password_hash(user[2], password):
            session.clear()
            session["user_id"] = user[0]
            session["jmeno"] = user[1]
            set_current_player(user[0], user[1])
            return redirect(url_for("home"))

        flash("Neplatné jméno nebo heslo.", "error")

    return render_template("login.html")


@app.route("/logout")
def logout():
    """Odhlásí aktuálního uživatele."""
    session.clear()
    clear_current_player()
    return redirect(url_for("home"))


if __name__ == "__main__":
    app.run()
