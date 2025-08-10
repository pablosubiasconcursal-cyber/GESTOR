import random
from backend.app.database import SessionLocal, init_db
from backend.app import models

def main():
    init_db()
    db = SessionLocal()
    shifts = [
        {"label": "Mañana", "start_time": "08:00", "end_time": "16:00", "hours": 8},
        {"label": "Tarde", "start_time": "16:00", "end_time": "00:00", "hours": 8},
        {"label": "Noche", "start_time": "00:00", "end_time": "08:00", "hours": 8},
    ]
    for s in shifts:
        if not db.query(models.Shift).filter_by(label=s["label"]).first():
            db.add(models.Shift(**s))
    db.commit()

    teams = ["Demandas", "Contact Center", "Administración"]
    skills_pool = ["juridico", "telefono", "backoffice"]
    for i in range(30):
        db.add(models.Employee(
            name=f"Empleado {i+1}",
            role=random.choice(["junior","senior"]),
            team=random.choice(teams),
            skills={"habilidades": random.sample(skills_pool, k=random.randint(1,2))},
            weekly_hours=40,
            preferences={"turnos_preferidos": ["08:00-16:00"] if random.random() < 0.3 else []},
            seniority=random.randint(0,10),
        ))
    db.commit()

    from datetime import date, timedelta
    today = date.today()
    start = today
    end = start + timedelta(days=6)
    slots = ["08:00-16:00", "16:00-00:00", "00:00-08:00"]
    mins = [5,3,2]
    for d in (start + timedelta(days=n) for n in range((end-start).days+1)):
        for team in teams:
            for slot, m in zip(slots, mins):
                db.add(models.CoverageNeed(
                    date=d.strftime("%Y-%m-%d"),
                    slot=slot,
                    team=team,
                    min_people=m,
                    required_skills={"habilidades": ["juridico"] if team=="Demandas" else []}
                ))
    db.commit()
    db.close()
    print("Seed completado.")

if __name__ == "__main__":
    main()
