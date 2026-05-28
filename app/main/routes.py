from flask import render_template, Blueprint
from datetime import datetime
from app.models import Certification, Contact, About, Project, GitHubProject, Skill, TimelineItem
from app.data import parse_date
from app import db
import math

main = Blueprint("main", __name__)


def calculate_experience_years(project_type):
    all_projects = list(Project.query.all())
    total_months = 0
    for project in all_projects:
        if hasattr(project, "types") and project.types:
            project_types = [t.strip() for t in project.types.split(",")]
            if project_type not in project_types:
                continue
        else:
            continue
        try:
            von = parse_date(project.von)
            bis = parse_date(project.bis)
            if von and bis:
                months_diff = (bis.year - von.year) * 12 + (bis.month - von.month)
                total_months += months_diff
        except Exception:
            continue
    if total_months > 0:
        years = total_months / 12
        rounded = math.floor(years * 2) / 2
        return rounded if rounded > 0 else 0.5
    return 0


@main.route("/")
def index():
    projects = sorted(Project.query.all(), key=lambda p: parse_date(p.bis), reverse=True)
    github_projects = GitHubProject.query.all()
    skills = sorted(Skill.query.all(), key=lambda s: s.name)
    about = About.query.first()
    contact = Contact.query.first()
    certifications = sorted(Certification.query.all(), key=lambda c: parse_date(c.date), reverse=True)
    timeline_items = (
        TimelineItem.query.filter_by(is_active=True)
        .order_by(TimelineItem.position)
        .all()
    )

    stats = {
        "years_dynamics": calculate_experience_years("dynamics"),
        "years_software": calculate_experience_years("software"),
        "total_projects": (lambda c: (c // 5) * 5 if c >= 5 else c)(Project.query.count()),
        "total_skills": (lambda c: (c // 5) * 5 if c >= 5 else c)(Skill.query.count()),
    }

    return render_template(
        "main/index.html",
        projects=projects,
        github_projects=github_projects,
        about=about,
        contact=contact,
        skills=skills,
        certifications=certifications,
        timeline_items=timeline_items,
        now=datetime.now(),
        stats=stats,
    )
