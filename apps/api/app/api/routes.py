from datetime import datetime, timezone
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select, desc
from sqlalchemy.orm import Session, selectinload
from app.db.session import get_db
from app.models.domain import ActivityLog, Agent, AgentStatus, Machine, Skill, SkillInjection
from app.schemas.domain import (
    ActivityOut,
    AgentOut,
    DashboardOut,
    MachineOut,
    SkillInjectionCreate,
    SkillInjectionOut,
    SkillOut,
    StatusUpdate,
)

router = APIRouter(prefix="/api")


@router.get("/health")
def health():
    return {"ok": True, "service": "mission-control-api"}


@router.get("/dashboard", response_model=DashboardOut)
def dashboard(db: Session = Depends(get_db)):
    agents = db.scalars(select(Agent).options(selectinload(Agent.machine), selectinload(Agent.status)).order_by(Agent.name)).all()
    skills = db.scalars(select(Skill).order_by(Skill.category, Skill.name)).all()
    injections = db.scalars(select(SkillInjection).order_by(desc(SkillInjection.requested_at)).limit(10)).all()
    activity = db.scalars(select(ActivityLog).order_by(desc(ActivityLog.timestamp)).limit(20)).all()
    machines = db.scalars(select(Machine).order_by(Machine.name)).all()
    return DashboardOut(agents=agents, skills=skills, injections=injections, activity=activity, machines=machines)


@router.get("/agents", response_model=list[AgentOut])
def agents(db: Session = Depends(get_db)):
    return db.scalars(select(Agent).options(selectinload(Agent.machine), selectinload(Agent.status)).order_by(Agent.name)).all()


@router.get("/agents/{agent_id}", response_model=AgentOut)
def agent(agent_id: str, db: Session = Depends(get_db)):
    record = db.scalar(select(Agent).options(selectinload(Agent.machine), selectinload(Agent.status)).where(Agent.agent_id == agent_id))
    if not record:
        raise HTTPException(status_code=404, detail="Agent not found")
    return record


@router.get("/skills", response_model=list[SkillOut])
def skills(db: Session = Depends(get_db)):
    return db.scalars(select(Skill).order_by(Skill.category, Skill.name)).all()


@router.get("/machines", response_model=list[MachineOut])
def machines(db: Session = Depends(get_db)):
    return db.scalars(select(Machine).order_by(Machine.name)).all()


@router.get("/activity", response_model=list[ActivityOut])
def activity(db: Session = Depends(get_db)):
    return db.scalars(select(ActivityLog).order_by(desc(ActivityLog.timestamp)).limit(100)).all()


@router.get("/injections", response_model=list[SkillInjectionOut])
def injections(db: Session = Depends(get_db)):
    return db.scalars(select(SkillInjection).order_by(desc(SkillInjection.requested_at)).limit(100)).all()


@router.post("/injections", response_model=SkillInjectionOut)
def create_injection(payload: SkillInjectionCreate, db: Session = Depends(get_db)):
    agent = db.get(Agent, payload.target_agent_id)
    skill = db.get(Skill, payload.skill_id)
    if not agent or not skill:
        raise HTTPException(status_code=400, detail="Invalid target agent or skill")

    status = "dry_run" if payload.dry_run else "queued"
    dry_run_output = (
        f"DRY RUN ONLY\n"
        f"Would copy {skill.source_path or '~/Splibit/skills/' + skill.skill_id} "
        f"to {agent.home_path or '~/Obsidian.Vaults/Kilroy/Angels/' + agent.agent_id}/skills/{skill.skill_id}/\n"
        f"Would append skill entry to {agent.agent_id}/IDENTITY.md\n"
        f"Would create forward git commit in splibit-identity."
    ) if payload.dry_run else None

    record = SkillInjection(
        target_agent_id=payload.target_agent_id,
        skill_id=payload.skill_id,
        status=status,
        operator=payload.operator,
        dry_run_output=dry_run_output,
    )
    db.add(record)
    db.add(ActivityLog(event_type="skill_inject", agent_id=payload.target_agent_id, description=f"Skill injection {status}: {payload.skill_id} → {payload.target_agent_id}"))
    db.commit()
    db.refresh(record)
    return record


@router.post("/status", response_model=dict)
def update_status(payload: StatusUpdate, db: Session = Depends(get_db)):
    agent = db.get(Agent, payload.agent_id)
    if not agent:
        raise HTTPException(status_code=404, detail="Agent not found")

    record = db.get(AgentStatus, payload.agent_id)
    if not record:
        record = AgentStatus(agent_id=payload.agent_id)
        db.add(record)

    for field, value in payload.model_dump(exclude={"agent_id"}).items():
        setattr(record, field, value)
    record.last_seen_at = datetime.now(timezone.utc)

    db.add(ActivityLog(event_type="heartbeat", agent_id=payload.agent_id, description=f"Heartbeat received: {payload.agent_id} is {payload.status}"))
    db.commit()
    return {"ok": True}
