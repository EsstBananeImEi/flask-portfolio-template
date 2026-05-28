# Flask Portfolio Template

A clean, minimal portfolio template built with Flask, SQLite and Alpine.js. Deploy it with Docker in minutes — no admin interface, no external database required.

## Features

- **Dark / Light Mode** — system preference + manual toggle
- **Projects Section** — carousel with detail drawer
- **Open Source Portfolio** — GitHub projects with WIP badge support
- **Skills** — filterable grid by category with search
- **Timeline** — animated career history
- **Certifications** — badge grid with modal
- **Contact** — social links section
- **Responsive** — mobile-first design

## Prerequisites

- [Docker](https://www.docker.com/) (recommended), **or** Python 3.12+

## Quickstart — Docker

```bash
git clone https://github.com/your-username/flask-portfolio-template.git
cd flask-portfolio-template
cp .env.example .env          # edit SECRET_KEY
docker compose up --build
```

Open [http://localhost:5000](http://localhost:5000).

## Quickstart — Local (Python)

```bash
git clone https://github.com/your-username/flask-portfolio-template.git
cd flask-portfolio-template
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env          # edit SECRET_KEY
mkdir -p data
python init_db.py
python run.py
```

Open [http://localhost:5000](http://localhost:5000).

## Customise your data

All content lives in `app/data/`. Edit the JSON files, then run `python init_db.py` (or restart the container — it runs automatically on startup).

### `contact.json`
| Field | Description |
|-------|-------------|
| `vorname` | First name |
| `nachname` | Last name |
| `email` | Contact email |
| `linkedin` | LinkedIn profile URL |
| `github` | GitHub profile URL |
| `profile_image` | Path to profile image (relative to `static/`) |

### `about.json`
| Field | Description |
|-------|-------------|
| `greeting` | Hero heading (e.g. "Hello, I'm Max!") |
| `short_description` | One-line tagline |
| `bio` | Longer bio paragraph |
| `role` | Job title shown in the header |
| `dynamics365_since` | Set to `null` if unused |

### `timeline.json`
Array of career entries:

| Field | Description |
|-------|-------------|
| `position` | Sort order (ascending) |
| `period_start` | Start year, e.g. `"2020"` |
| `period_end` | End year or `"Heute"` |
| `title` | Job title |
| `company` | Company name |
| `description` | Role description |
| `badge` | Optional badge text (e.g. `"Aktuell"`) |
| `badge_color` | `success`, `primary`, `accent`, or `warning` |
| `icon_type` | `briefcase`, `code`, or `microsoft` |
| `tags` | Comma-separated technology tags |
| `is_active` | `true` to show, `false` to hide |

### `projects.json`
Array of portfolio projects:

| Field | Description |
|-------|-------------|
| `title` | Project name |
| `shortDescription` | One-line summary |
| `rolle` | Your role in the project |
| `description` | Full description |
| `aufgaben` | Array of task/bullet strings |
| `technologien` | Comma-separated technologies |
| `von` | Start date, e.g. `"03/2023"` |
| `bis` | End date, e.g. `"12/2023"` or `"Aktuell"` |
| `logo` | Path to logo image (relative to `static/`) |
| `link` | Optional URL |
| `types` | Comma-separated type tags (e.g. `"software,web"`) |

### `github_projects.json`
Array of GitHub / open source projects:

| Field | Description |
|-------|-------------|
| `title` | Repository name |
| `shortDescription` | One-line summary |
| `description` | Full description |
| `link` | GitHub repository URL |
| `website` | Optional live demo URL (hidden when `wip: true`) |
| `technologien` | Comma-separated technologies |
| `logo` | Path to logo image |
| `wip` | `true` to show WIP stamp |

### `skills.json`
Array of skills:

| Field | Description |
|-------|-------------|
| `name` | Skill name |
| `level` | `Beginner`, `Intermediate`, `Advanced`, or `Expert` |
| `icon` | DevIcon class (e.g. `devicon-python-plain`) or path to custom SVG |
| `info` | Short tagline |
| `description` | Longer description shown in the modal |
| `link` | Official documentation URL |
| `category` | `frontend`, `backend`, `cloud`, or `tools` |

### `certs.json`
Array of certifications:

| Field | Description |
|-------|-------------|
| `name` | Certification name |
| `description` | Short description |
| `date` | Date in `MM/YYYY` format |
| `image` | Path to badge image |
| `link` | Optional verification URL |

## Add custom logo images

Place images in `app/static/images/` and reference them in JSON as `"static/images/your-image.png"`.

## Production deployment (nginx)

```nginx
server {
    listen 80;
    server_name your-domain.com;

    location / {
        proxy_pass http://localhost:5000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

For HTTPS use [Certbot](https://certbot.eff.org/): `certbot --nginx -d your-domain.com`

## Environment variables

| Variable | Required | Default | Description |
|----------|----------|---------|-------------|
| `SECRET_KEY` | **Yes** | `change-me` | Flask session secret — use a random 32+ char string |
| `DATABASE_URI` | No | `sqlite:////data/portfolio.db` | SQLAlchemy DB URI |
| `FLASK_DEBUG` | No | `false` | Enable debug mode |
| `SESSION_COOKIE_SECURE` | No | `false` | Set to `true` behind HTTPS |

## License

MIT
