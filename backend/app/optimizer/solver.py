from datetime import datetime, timedelta

def parse_time_range(slot):
    start, end = slot.split("-")
    fmt = "%H:%M"
    t1 = datetime.strptime(start, fmt)
    t2 = datetime.strptime(end, fmt)
    hours = (t2 - t1).seconds // 3600
    return start, end, hours

def last_assignment_time(eid, assignments):
    for a in reversed(assignments):
        if a["employee_id"] == eid:
            d = datetime.strptime(a["date"] + " " + a["slot"].split("-")[1], "%Y-%m-%d %H:%M")
            return d
    return None

def greedy_plan(db, models, start_date_str: str, end_date_str: str):
    employees = db.query(models.Employee).all()
    shifts = db.query(models.Shift).all()
    coverage = db.query(models.CoverageNeed).all()
    incidents = db.query(models.Incident).all()

    start_date = datetime.strptime(start_date_str, "%Y-%m-%d").date()
    end_date = datetime.strptime(end_date_str, "%Y-%m-%d").date()

    shift_by_slot = {f"{s.start_time}-{s.end_time}": s for s in shifts}

    from collections import defaultdict
    weekly_hours = defaultdict(int)
    assignments = []
    conflicts = []

    current = start_date
    while current <= end_date:
        date_str = current.strftime("%Y-%m-%d")
        if current.weekday() == 0:
            weekly_hours = defaultdict(int)
        needs_today = [c for c in coverage if c.date == date_str]
        for need in needs_today:
            slot = need.slot; team = need.team
            _, _, hours = parse_time_range(slot)
            shift = shift_by_slot.get(slot) or next((x for x in shifts if x.hours == hours), None)
            if not shift:
                conflicts.append(f"No shift for {slot} {date_str}"); continue
            cands = []
            for e in employees:
                if e.team != team: continue
                have = set(e.skills.get("habilidades", []))
                need_sk = set(need.required_skills.get("habilidades", []))
                if not need_sk.issubset(have): continue
                if any(inc.employee_id==e.id and inc.start_date<=date_str<=inc.end_date for inc in incidents): continue
                if weekly_hours[e.id] + shift.hours > e.weekly_hours: continue
                last_end = last_assignment_time(e.id, assignments)
                if last_end:
                    start_dt = datetime.strptime(date_str + " " + shift.start_time, "%Y-%m-%d %H:%M")
                    if (start_dt - last_end).total_seconds()/3600.0 < 12: continue
                penalty = 0
                if date_str in set(e.preferences.get("no_disponible", [])): penalty += 5
                pref_slots = set(e.preferences.get("turnos_preferidos", []))
                if pref_slots and slot not in pref_slots: penalty += 1
                penalty -= min(e.seniority,5)*0.1
                cands.append((penalty, e))
            cands.sort(key=lambda x: x[0])
            assigned = 0
            used_ids = set(a["employee_id"] for a in assignments if a["date"]==date_str and a["slot"]==slot)
            for _, e in cands:
                if e.id in used_ids: continue
                assignments.append({"plan_id":"","date":date_str,"slot":slot,"employee_id":e.id,"shift_id":shift.id,"source":"auto"})
                weekly_hours[e.id] += shift.hours
                assigned += 1
                if assigned >= need.min_people: break
            if assigned < need.min_people:
                conflicts.append(f"Cobertura insuficiente {date_str} {slot} {team}: {assigned}/{need.min_people}")
        current += timedelta(days=1)
    metrics = {"days": (end_date-start_date).days+1, "assignments": len(assignments), "conflicts": len(conflicts)}
    return assignments, metrics, conflicts
