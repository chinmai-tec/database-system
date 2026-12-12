# Esports Database System

A Flask + SQLite web app for managing esports players, teams, and tournaments, with an admin login and a dashboard that shows each team's roster.

## Features

- **Admin login** with session-based authentication; all pages require login
- **Dashboard** with totals (players, teams, tournaments, games), team rosters, and the 5 latest tournaments
- **Players**: list, add, and delete
- **Teams**: list with player counts, and delete (also removes the team's players)
- **Tournaments**: list and delete
- Adding a player to a team that doesn't exist yet creates the team automatically
- Per-game accent colors (Valorant, CS2, League of Legends, with fallback colors for other games)
- Form validation (all fields required, age must be 10 to 60)

## Tech Stack

- **Backend:** Python, Flask
- **Database:** SQLite (`esports.db`)
- **Frontend:** Jinja2 templates, HTML, CSS

## Project Structure

```
database-system/
├── app.py            # Flask app, routes, and database helpers
├── esports.db        # SQLite database
└── templates/
    ├── login.html
    ├── dashboard.html
    ├── players.html
    ├── teams.html
    ├── tournaments.html
    └── add_player.html
```

## Getting Started

### Prerequisites

- Python 3.8+
- pip

### Installation

```bash
git clone https://github.com/chinmai-tec/database-system.git
cd database-system

python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

pip install flask
```

### Run

```bash
python app.py
```

Open **http://127.0.0.1:5000** and log in.

## Configuration

Settings are read from environment variables:

| Variable         | Default                     | Description                  |
|------------------|-----------------------------|------------------------------|
| `SECRET_KEY`     | `change-me-before-deploying`| Flask session signing key    |
| `ADMIN_USER`     | `admin`                     | Admin username               |
| `ADMIN_PASSWORD` | `admin`                     | Admin password               |

> **Important:** change all three before deploying anywhere public.

Example:

```bash
export SECRET_KEY="a-long-random-string"
export ADMIN_USER="myadmin"
export ADMIN_PASSWORD="a-strong-password"
python app.py
```

## Database Schema

**Teams**

| Column     | Description          |
|------------|----------------------|
| `TEAM_ID`  | Primary key          |
| `TEAM_NAME`| Team name            |
| `GAME`     | Game the team plays  |
| `COUNTRY`  | Team's country       |

**Players**

| Column      | Description                   |
|-------------|-------------------------------|
| `PLAYER_ID` | Primary key                   |
| `GAMERTAG`  | In-game name                  |
| `REALNAME`  | Real name                     |
| `AGE`       | Age                           |
| `ROLE`      | In-game role                  |
| `TEAM_ID`   | Foreign key to `Teams`        |

**Tournaments**

| Column          | Description |
|-----------------|-------------|
| `TOURNAMENT_ID` | Primary key |
| ...             | Other tournament details |

## Routes

| Route                          | Method | Description                    |
|--------------------------------|--------|--------------------------------|
| `/login`, `/logout`            | GET/POST | Admin authentication         |
| `/`                            | GET    | Dashboard                      |
| `/players`                     | GET    | List players                   |
| `/players/add`                 | GET/POST | Add a player                 |
| `/players/<id>/delete`         | POST   | Delete a player                |
| `/teams`                       | GET    | List teams                     |
| `/teams/<id>/delete`           | POST   | Delete a team and its players  |
| `/tournaments`                 | GET    | List tournaments               |
| `/tournaments/<id>/delete`     | POST   | Delete a tournament            |

## Roadmap

- Edit players, teams, and tournaments
- Add tournaments from the UI
- Search and filtering

## License

Add your license here (e.g., MIT).
