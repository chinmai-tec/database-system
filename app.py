import os
import sqlite3
from functools import wraps

from flask import (Flask, flash, g, redirect, render_template, request,
                   session, url_for)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATABASE = os.path.join(BASE_DIR, "esports.db")

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "change-me-before-deploying")

ADMIN_USER = os.environ.get("ADMIN_USER", "admin")
ADMIN_PASSWORD = os.environ.get("ADMIN_PASSWORD", "admin")

# Every game gets a colour that is reused on rows, avatars and tags.
GAME_COLORS = {
    "Valorant": "#ff4655",
    "CS2": "#f5a524",
    "League of Legends": "#c8aa6e",
}
FALLBACK_COLORS = ["#4cc9f0", "#7ae582", "#f78fb3", "#b794f6"]


def game_color(game):
    if game in GAME_COLORS:
        return GAME_COLORS[game]
    return FALLBACK_COLORS[sum(map(ord, game or "")) % len(FALLBACK_COLORS)]


app.jinja_env.globals["game_color"] = game_color


# ---------- database ----------

def get_db():
    if "db" not in g:
        g.db = sqlite3.connect(DATABASE)
        g.db.row_factory = sqlite3.Row
        g.db.execute("PRAGMA foreign_keys = ON")
    return g.db


@app.teardown_appcontext
def close_db(_error):
    db = g.pop("db", None)
    if db is not None:
        db.close()


def login_required(view):
    @wraps(view)
    def wrapped(*args, **kwargs):
        if "user" not in session:
            return redirect(url_for("login"))
        return view(*args, **kwargs)
    return wrapped


@app.context_processor
def sidebar_counts():
    """Numbers shown next to the sidebar links."""
    if "user" not in session:
        return {}
    db = get_db()
    return {"counts": {
        "players": db.execute("SELECT COUNT(*) FROM Players").fetchone()[0],
        "teams": db.execute("SELECT COUNT(*) FROM Teams").fetchone()[0],
        "tournaments": db.execute("SELECT COUNT(*) FROM Tournaments").fetchone()[0],
    }}


# ---------- auth ----------

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")
        if username == ADMIN_USER and password == ADMIN_PASSWORD:
            session["user"] = username
            return redirect(url_for("dashboard"))
        flash("Wrong username or password. Try again.", "error")
    return render_template("login.html")


@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))


# ---------- pages ----------

@app.route("/")
@login_required
def dashboard():
    db = get_db()
    stats = db.execute("""
        SELECT
            (SELECT COUNT(*) FROM Players)               AS players,
            (SELECT COUNT(*) FROM Teams)                 AS teams,
            (SELECT COUNT(*) FROM Tournaments)           AS tournaments,
            (SELECT COUNT(DISTINCT GAME) FROM Teams)     AS games
    """).fetchone()

    teams = db.execute(
        "SELECT TEAM_ID, TEAM_NAME, GAME, COUNTRY FROM Teams ORDER BY TEAM_NAME"
    ).fetchall()

    roster = {}
    for p in db.execute("SELECT GAMERTAG, ROLE, TEAM_ID FROM Players ORDER BY GAMERTAG"):
        roster.setdefault(p["TEAM_ID"], []).append(p)

    tournaments = db.execute(
        "SELECT * FROM Tournaments ORDER BY TOURNAMENT_ID DESC LIMIT 5"
    ).fetchall()

    return render_template("dashboard.html", stats=stats, teams=teams,
                           roster=roster, tournaments=tournaments)


@app.route("/players")
@login_required
def players():
    rows = get_db().execute("""
        SELECT P.PLAYER_ID, P.GAMERTAG, P.REALNAME, P.AGE, P.ROLE,
               T.TEAM_NAME, T.GAME
        FROM Players P
        LEFT JOIN Teams T ON P.TEAM_ID = T.TEAM_ID
        ORDER BY P.PLAYER_ID
    """).fetchall()
    return render_template("players.html", players=rows)


@app.route("/teams")
@login_required
def teams():
    rows = get_db().execute("""
        SELECT T.TEAM_ID, T.TEAM_NAME, T.GAME, T.COUNTRY,
               COUNT(P.PLAYER_ID) AS TOTAL_PLAYERS
        FROM Teams T
        LEFT JOIN Players P ON P.TEAM_ID = T.TEAM_ID
        GROUP BY T.TEAM_ID
        ORDER BY T.TEAM_ID
    """).fetchall()
    return render_template("teams.html", teams=rows)


@app.route("/tournaments")
@login_required
def tournaments():
    rows = get_db().execute(
        "SELECT * FROM Tournaments ORDER BY TOURNAMENT_ID"
    ).fetchall()
    return render_template("tournaments.html", tournaments=rows)


# ---------- add player ----------

@app.route("/players/add", methods=["GET", "POST"])
@login_required
def add_player():
    db = get_db()
    form = request.form if request.method == "POST" else {}

    if request.method == "POST":
        gamer_tag = form.get("gamer_tag", "").strip()
        real_name = form.get("real_name", "").strip()
        role = form.get("role", "").strip()
        team_name = form.get("team_name", "").strip()
        game = form.get("game", "").strip()
        country = form.get("country", "").strip() or "Unknown"

        try:
            age = int(form.get("age", ""))
        except ValueError:
            age = None

        if not all([gamer_tag, real_name, role, team_name, game]):
            flash("Fill in every field before saving.", "error")
        elif age is None or not 10 <= age <= 60:
            flash("Age must be a number between 10 and 60.", "error")
        else:
            team = db.execute(
                "SELECT TEAM_ID FROM Teams WHERE TEAM_NAME = ? AND GAME = ?",
                (team_name, game),
            ).fetchone()

            if team is None:
                cur = db.execute(
                    "INSERT INTO Teams (TEAM_NAME, GAME, COUNTRY) VALUES (?, ?, ?)",
                    (team_name, game, country),
                )
                team_id = cur.lastrowid
            else:
                team_id = team["TEAM_ID"]

            db.execute(
                "INSERT INTO Players (GAMERTAG, REALNAME, AGE, ROLE, TEAM_ID) "
                "VALUES (?, ?, ?, ?, ?)",
                (gamer_tag, real_name, age, role, team_id),
            )
            db.commit()
            flash(f"{gamer_tag} was added to {team_name}.", "success")
            return redirect(url_for("players"))

    team_options = db.execute(
        "SELECT DISTINCT TEAM_NAME FROM Teams ORDER BY TEAM_NAME").fetchall()
    game_options = db.execute(
        "SELECT DISTINCT GAME FROM Teams ORDER BY GAME").fetchall()
    role_options = db.execute(
        "SELECT DISTINCT ROLE FROM Players WHERE ROLE IS NOT NULL ORDER BY ROLE").fetchall()

    return render_template("add_player.html", form=form,
                           team_options=team_options,
                           game_options=game_options,
                           role_options=role_options)


# ---------- delete ----------

@app.post("/players/<int:player_id>/delete")
@login_required
def delete_player(player_id):
    db = get_db()
    db.execute("DELETE FROM Players WHERE PLAYER_ID = ?", (player_id,))
    db.commit()
    flash("Player deleted.", "success")
    return redirect(url_for("players"))


@app.post("/teams/<int:team_id>/delete")
@login_required
def delete_team(team_id):
    db = get_db()
    db.execute("DELETE FROM Players WHERE TEAM_ID = ?", (team_id,))
    db.execute("DELETE FROM Teams WHERE TEAM_ID = ?", (team_id,))
    db.commit()
    flash("Team and its players deleted.", "success")
    return redirect(url_for("teams"))


@app.post("/tournaments/<int:tournament_id>/delete")
@login_required
def delete_tournament(tournament_id):
    db = get_db()
    db.execute("DELETE FROM Tournaments WHERE TOURNAMENT_ID = ?", (tournament_id,))
    db.commit()
    flash("Tournament deleted.", "success")
    return redirect(url_for("tournaments"))


if __name__ == "__main__":
    app.run(debug=True)
