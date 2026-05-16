from datetime import datetime
from pydantic import BaseModel, ConfigDict


class MachineOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    machine_id: str
    name: str
    hostname: str | None = None
    os: str | None = None
    tailscale_name: str | None = None
    ip_address: str | None = None
    location: str | None = None
    is_online: bool
    last_seen_at: datetime | None = None
    daemon_version: str | None = None


class AgentStatusOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    agent_id: str
    status: str
    current_task: str | None = None
    pid: int | None = None
    cpu_pct: float | None = None
    mem_mb: float | None = None
    runtime_state: str | None = None
    session_id: str | None = None
    last_error: str | None = None
    daemon_version: str | None = None
    last_seen_at: datetime


class AgentOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    agent_id: str
    name: str
    emoji: str
    role: str
    runtime: str
    accent_color: str
    home_path: str | None = None
    is_active: bool
    machine_id: str | None = None
    machine: MachineOut | None = None
    status: AgentStatusOut | None = None


class SkillOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    skill_id: str
    name: str
    version: str
    category: str
    description: str | None = None
    source_path: str | None = None
    manifest_json: str | None = None


class SkillInjectionCreate(BaseModel):
    target_agent_id: str
    skill_id: str
    operator: str = "Kilroy"
    dry_run: bool = True


class SkillInjectionOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    target_agent_id: str
    skill_id: str
    status: str
    dry_run_output: str | None = None
    actual_output: str | None = None
    operator: str
    requested_at: datetime
    completed_at: datetime | None = None


class ActivityOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    event_type: str
    agent_id: str | None = None
    description: str
    metadata_json: str | None = None
    timestamp: datetime


class StatusUpdate(BaseModel):
    agent_id: str
    status: str = "running"
    current_task: str | None = None
    pid: int | None = None
    cpu_pct: float | None = None
    mem_mb: float | None = None
    runtime_state: str | None = None
    session_id: str | None = None
    last_error: str | None = None
    daemon_version: str | None = None


class DashboardOut(BaseModel):
    agents: list[AgentOut]
    skills: list[SkillOut]
    injections: list[SkillInjectionOut]
    activity: list[ActivityOut]
    machines: list[MachineOut]
