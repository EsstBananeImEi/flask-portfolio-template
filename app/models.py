from app import db


class Contact(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    vorname = db.Column(db.String(255), nullable=False)
    nachname = db.Column(db.String(255), nullable=False)
    email = db.Column(db.String(255), nullable=False)
    linkedin = db.Column(db.String(255), nullable=False)
    github = db.Column(db.String(255), nullable=False)
    profile_image = db.Column(db.String(255), nullable=False)

    def get_full_name(self):
        return f"{self.vorname} {self.nachname}"


class About(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    greeting = db.Column(db.String(255), nullable=False)
    short_description = db.Column(db.Text, nullable=True)
    bio = db.Column(db.Text, nullable=False)
    role = db.Column(db.String(255), nullable=True)
    dynamics365_since = db.Column(db.Integer, nullable=True)


class Task(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    description = db.Column(db.String(255), nullable=False)
    project_id = db.Column(db.Integer, db.ForeignKey("project.id"), nullable=False)

    def __init__(self, description, project_id) -> None:
        self.description = description
        self.project_id = project_id
        super().__init__()


class Project(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(255), nullable=False)
    shortDescription = db.Column(db.String(255), nullable=False)
    rolle = db.Column(db.String(255), nullable=False)
    description = db.Column(db.Text, nullable=False)
    tasks = db.relationship("Task", backref="project", lazy=True)
    technologien = db.Column(db.String(255), nullable=False)
    von = db.Column(db.String(255), nullable=False)
    bis = db.Column(db.String(255), nullable=False)
    logo = db.Column(db.String(255), nullable=False)
    link = db.Column(db.String(255), nullable=True)
    types = db.Column(db.String(255), nullable=True)

    def __init__(self, **kwargs):
        tasks_data = kwargs.pop("aufgaben", None)
        super().__init__(**kwargs)
        if tasks_data:
            self.tasks = [Task(description=desc, project_id=id) for desc in tasks_data]


class GitHubProject(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(255), nullable=False)
    shortDescription = db.Column(db.String(255), nullable=False)
    types = db.Column(db.String(255), nullable=True)
    description = db.Column(db.Text, nullable=False)
    link = db.Column(db.String(255), nullable=False)
    website = db.Column(db.String(255), nullable=True)
    technologien = db.Column(db.String(255), nullable=False)
    logo = db.Column(db.String(255), nullable=False)
    wip = db.Column(db.Boolean, nullable=False)

    def __init__(self, title, shortDescription, description, link, technologien, logo,
                 wip=False, types=None, website=None):
        self.title = title
        self.shortDescription = shortDescription
        self.description = description
        self.link = link
        self.website = website
        self.technologien = technologien
        self.logo = logo
        self.wip = wip
        self.types = types


class Skill(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(255), nullable=False)
    level = db.Column(db.String(255), nullable=False)
    icon = db.Column(db.String(255), nullable=False)
    info = db.Column(db.String(255), nullable=False)
    description = db.Column(db.String(255), nullable=False)
    link = db.Column(db.String(255), nullable=False)
    category = db.Column(db.String(255), nullable=False, default="tools")

    def __init__(self, name, level, icon, info, description, link, category="tools"):
        self.name = name
        self.level = level
        self.icon = icon
        self.info = info
        self.description = description
        self.link = link
        self.category = category


class Certification(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(255), nullable=False)
    description = db.Column(db.String(255), nullable=False)
    date = db.Column(db.String(255), nullable=False)
    link = db.Column(db.String(255), nullable=True)
    image = db.Column(db.String(255), nullable=False)

    def __init__(self, name, description, date, image, link=None):
        self.name = name
        self.description = description
        self.date = date
        self.link = link
        self.image = image


class TimelineItem(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    position = db.Column(db.Integer, nullable=False, default=0)
    period_start = db.Column(db.String(50), nullable=False)
    period_end = db.Column(db.String(50), nullable=False)
    title = db.Column(db.String(255), nullable=False)
    company = db.Column(db.String(255), nullable=False)
    description = db.Column(db.Text, nullable=False)
    badge = db.Column(db.String(100), nullable=True)
    badge_color = db.Column(db.String(50), nullable=True, default="success")
    icon_type = db.Column(db.String(50), nullable=True, default="briefcase")
    tags = db.Column(db.String(500), nullable=True)
    is_active = db.Column(db.Boolean, nullable=False, default=True)

    def __init__(self, position, period_start, period_end, title, company, description,
                 badge=None, badge_color=None, icon_type=None, tags=None, is_active=True):
        self.position = position
        self.period_start = period_start
        self.period_end = period_end
        self.title = title
        self.company = company
        self.description = description
        self.badge = badge
        self.badge_color = badge_color
        self.icon_type = icon_type
        self.tags = tags
        self.is_active = is_active
