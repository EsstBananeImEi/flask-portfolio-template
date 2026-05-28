from app import create_app, db
from app.data import load_json
from app.models import (
    About,
    Certification,
    Contact,
    GitHubProject,
    Project,
    Skill,
    Task,
    TimelineItem,
)

app = create_app()


def upsert_single(cls, data):
    obj = cls.query.first()
    if obj:
        for k, v in data.items():
            setattr(obj, k, v)
    else:
        db.session.add(cls(**data))


def upsert_by_title(cls, data_list):
    for data in data_list:
        obj = cls.query.filter_by(title=data["title"]).first()
        if obj:
            for k, v in data.items():
                setattr(obj, k, v)
        else:
            db.session.add(cls(**data))


def upsert_by_name(cls, data_list):
    for data in data_list:
        obj = cls.query.filter_by(name=data["name"]).first()
        if obj:
            for k, v in data.items():
                setattr(obj, k, v)
        else:
            db.session.add(cls(**data))


def upsert_projects(data_list):
    for data in data_list:
        tasks_data = data.pop("aufgaben", None)
        obj = Project.query.filter_by(title=data["title"]).first()
        if obj:
            for k, v in data.items():
                setattr(obj, k, v)
            if tasks_data is not None:
                Task.query.filter_by(project_id=obj.id).delete()
                obj.tasks = [Task(description=desc, project_id=obj.id) for desc in tasks_data]
        else:
            new_obj = Project(**data)
            if tasks_data:
                new_obj.tasks = [Task(description=desc, project_id=0) for desc in tasks_data]
            db.session.add(new_obj)


def upsert_timeline(data_list):
    for data in data_list:
        obj = TimelineItem.query.filter_by(
            title=data["title"], company=data["company"]
        ).first()
        if obj:
            for k, v in data.items():
                setattr(obj, k, v)
        else:
            db.session.add(TimelineItem(**data))


with app.app_context():
    db.create_all()

    upsert_single(About, load_json("app/data/about.json"))
    upsert_single(Contact, load_json("app/data/contact.json"))
    upsert_by_name(Skill, load_json("app/data/skills.json"))
    upsert_by_name(Certification, load_json("app/data/certs.json"))
    upsert_by_title(GitHubProject, load_json("app/data/github_projects.json"))
    upsert_projects(load_json("app/data/projects.json"))
    upsert_timeline(load_json("app/data/timeline.json"))

    db.session.commit()
    print("Datenbank erfolgreich initialisiert.")
    print("Passe die JSON-Dateien in app/data/ an und führe dieses Skript erneut aus.")

