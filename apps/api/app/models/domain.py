from __future__ import annotations

from datetime import datetime
from sqlalchemy import Boolean, DateTime, Float, ForeignKey, Integer, String, Text, UniqueConstraint, func
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.db.session import Base


class TimestampMixin:
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), nullable=False)


class Machine(Base, TimestampMixin):
    __tablename__ = "machines"

    machine_id: Mapped[str] = mapped_column(String(80), primary_key=True)
    name: Mapped[str] = mapped_column(String(120), nullable=False)
    hostname: Mapped[str | None] = mapped_column(String(160))
    os: Mapped[str | None] = mapped_column(String(80))
    tailscale_name: Mapped[str | None] = mapped_column(String(160))
    ip_address: Mapped[str | None] = mapped_column(String(64))
    location: Mapped[str | None] = mapped_column(String(120))
    is_online: Mapped[bool] = mapped_column(Boolean, default=False)
    last_seen_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    daemon_version: Mapped[str | None] = mapped_column(String(40))

    agents: Mapped[list[Agent]] = relationship(back_populates="machine")


class Agent(Base, TimestampMixin):
    __tablename__ = "agents"

    agent_id: Mapped[str] = mapped_column(String(80), primary_key=True)
    name: Mapped[str] = mapped_column(String(120), nullable=False)
    emoji: Mapped[str] = mapped_column(String(16), nullable=False)
    role: Mapped[str] = mapped_column(String(120), nullable=False)
    runtime: Mapped[str] = mapped_column(String(80), nullable=False)
    accent_color: Mapped[str] = mapped_column(String(16), default="#FFD447")
    home_path: Mapped[str | None] = mapped_column(Text)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)
    machine_id: Mapped[str | None] = mapped_column(ForeignKey("machines.machine_id"))

    machine: Mapped[Machine | None] = relationship(back_populates="agents")
    status: Mapped[AgentStatus | None] = relationship(back_populates="agent", uselist=False, cascade="all, delete-orphan")
    skill_installations: Mapped[list[SkillInstallation]] = relationship(back_populates="agent")
    identity_files: Mapped[list[IdentityFile]] = relationship(back_populates="agent")


class AgentStatus(Base):
    __tablename__ = "agent_status"

    agent_id: Mapped[str] = mapped_column(ForeignKey("agents.agent_id"), primary_key=True)
    status: Mapped[str] = mapped_column(String(40), default="dormant")
    current_task: Mapped[str | None] = mapped_column(Text)
    pid: Mapped[int | None] = mapped_column(Integer)
    cpu_pct: Mapped[float | None] = mapped_column(Float)
    mem_mb: Mapped[float | None] = mapped_column(Float)
    runtime_state: Mapped[str | None] = mapped_column(String(80))
    session_id: Mapped[str | None] = mapped_column(String(120))
    last_error: Mapped[str | None] = mapped_column(Text)
    daemon_version: Mapped[str | None] = mapped_column(String(40))
    last_seen_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), nullable=False)

    agent: Mapped[Agent] = relationship(back_populates="status")


class Skill(Base, TimestampMixin):
    __tablename__ = "skills"

    skill_id: Mapped[str] = mapped_column(String(120), primary_key=True)
    name: Mapped[str] = mapped_column(String(160), nullable=False)
    version: Mapped[str] = mapped_column(String(40), nullable=False)
    category: Mapped[str] = mapped_column(String(80), nullable=False)
    description: Mapped[str | None] = mapped_column(Text)
    source_path: Mapped[str | None] = mapped_column(Text)
    manifest_json: Mapped[str | None] = mapped_column(Text)

    installations: Mapped[list[SkillInstallation]] = relationship(back_populates="skill")


class SkillInstallation(Base):
    __tablename__ = "skill_installations"
    __table_args__ = (UniqueConstraint("agent_id", "skill_id", name="uq_agent_skill"),)

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    agent_id: Mapped[str] = mapped_column(ForeignKey("agents.agent_id"), nullable=False)
    skill_id: Mapped[str] = mapped_column(ForeignKey("skills.skill_id"), nullable=False)
    installed_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    installed_by: Mapped[str] = mapped_column(String(120), default="Kilroy")
    commit_hash: Mapped[str | None] = mapped_column(String(80))

    agent: Mapped[Agent] = relationship(back_populates="skill_installations")
    skill: Mapped[Skill] = relationship(back_populates="installations")


class SkillInjection(Base):
    __tablename__ = "skill_injections"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    target_agent_id: Mapped[str] = mapped_column(ForeignKey("agents.agent_id"), nullable=False)
    skill_id: Mapped[str] = mapped_column(ForeignKey("skills.skill_id"), nullable=False)
    status: Mapped[str] = mapped_column(String(40), default="queued")
    dry_run_output: Mapped[str | None] = mapped_column(Text)
    actual_output: Mapped[str | None] = mapped_column(Text)
    operator: Mapped[str] = mapped_column(String(120), default="Kilroy")
    requested_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    completed_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))

    target_agent: Mapped[Agent] = relationship()
    skill: Mapped[Skill] = relationship()


class IdentityFile(Base):
    __tablename__ = "identity_files"
    __table_args__ = (UniqueConstraint("agent_id", "file_type", name="uq_agent_file_type"),)

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    agent_id: Mapped[str] = mapped_column(ForeignKey("agents.agent_id"), nullable=False)
    file_type: Mapped[str] = mapped_column(String(40), nullable=False)
    current_version: Mapped[str] = mapped_column(String(40), default="v1.0.0")
    repo_path: Mapped[str] = mapped_column(Text, nullable=False)

    agent: Mapped[Agent] = relationship(back_populates="identity_files")
    commits: Mapped[list[IdentityCommit]] = relationship(back_populates="identity_file")


class IdentityCommit(Base):
    __tablename__ = "identity_commits"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    identity_file_id: Mapped[int] = mapped_column(ForeignKey("identity_files.id"), nullable=False)
    version: Mapped[str] = mapped_column(String(40), nullable=False)
    commit_hash: Mapped[str] = mapped_column(String(80), nullable=False)
    message: Mapped[str] = mapped_column(Text, nullable=False)
    diff_summary: Mapped[str | None] = mapped_column(Text)
    author: Mapped[str] = mapped_column(String(120), default="Kilroy")
    committed_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), nullable=False)

    identity_file: Mapped[IdentityFile] = relationship(back_populates="commits")


class ActivityLog(Base):
    __tablename__ = "activity_log"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    event_type: Mapped[str] = mapped_column(String(80), nullable=False)
    agent_id: Mapped[str | None] = mapped_column(ForeignKey("agents.agent_id"))
    description: Mapped[str] = mapped_column(Text, nullable=False)
    metadata_json: Mapped[str | None] = mapped_column(Text)
    timestamp: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), nullable=False)

    agent: Mapped[Agent | None] = relationship()


class Mission(Base, TimestampMixin):
    __tablename__ = "missions"

    mission_id: Mapped[str] = mapped_column(String(120), primary_key=True)
    title: Mapped[str] = mapped_column(String(180), nullable=False)
    objective: Mapped[str | None] = mapped_column(Text)
    status: Mapped[str] = mapped_column(String(40), default="planning")
    commander_id: Mapped[str | None] = mapped_column(ForeignKey("agents.agent_id"))
    priority: Mapped[str] = mapped_column(String(40), default="normal")
    due_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    summary: Mapped[str | None] = mapped_column(Text)

    commander: Mapped[Agent | None] = relationship()


class KnowledgePack(Base, TimestampMixin):
    __tablename__ = "knowledge_packs"

    pack_id: Mapped[str] = mapped_column(String(120), primary_key=True)
    name: Mapped[str] = mapped_column(String(180), nullable=False)
    version: Mapped[str] = mapped_column(String(40), default="v1")
    category: Mapped[str] = mapped_column(String(80), default="General")
    source_path: Mapped[str | None] = mapped_column(Text)
    description: Mapped[str | None] = mapped_column(Text)
    manifest_json: Mapped[str | None] = mapped_column(Text)
