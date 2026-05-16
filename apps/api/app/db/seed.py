from datetime import datetime, timezone
from sqlalchemy import select
from sqlalchemy.orm import Session
from app.models.domain import (
    ActivityLog,
    Agent,
    AgentStatus,
    IdentityCommit,
    IdentityFile,
    KnowledgePack,
    Machine,
    Mission,
    Skill,
    SkillInjection,
    SkillInstallation,
)


def seed_if_empty(db: Session) -> None:
    existing = db.scalar(select(Agent).limit(1))
    if existing:
        return

    machines = [
        Machine(machine_id="mac-mini", name="Mac Mini", hostname="kilroy-mac-mini", os="macOS", tailscale_name="mac-mini.kilroy.ts", is_online=True, last_seen_at=datetime.now(timezone.utc), daemon_version="0.1.0"),
        Machine(machine_id="dev-machine", name="Dev Machine", hostname="kilroy-dev", os="macOS", tailscale_name="dev.kilroy.ts", is_online=True, last_seen_at=datetime.now(timezone.utc), daemon_version="0.1.0"),
        Machine(machine_id="windows-pc", name="Windows PC", hostname="CLX", os="Windows", tailscale_name="clx.kilroy.ts", is_online=True, last_seen_at=datetime.now(timezone.utc), daemon_version="0.1.0"),
        Machine(machine_id="macbook-pro-16", name="MacBook Pro 16", hostname="kilroy-mbp", os="macOS", tailscale_name="mbp.kilroy.ts", is_online=False, daemon_version="session-only"),
    ]
    db.add_all(machines)

    agents = [
        Agent(agent_id="stella", name="Stella", emoji="🌟", role="Orchestrator", runtime="openclaw", accent_color="#FFD447", machine_id="mac-mini", home_path="~/Obsidian.Vaults/Kilroy/Angels/stella/"),
        Agent(agent_id="harriet", name="Harriet", emoji="🔮", role="Intelligence", runtime="openclaw", accent_color="#9F7AEA", machine_id="mac-mini", home_path="~/Obsidian.Vaults/Kilroy/Angels/harriet/"),
        Agent(agent_id="ada", name="Ada", emoji="⚙️", role="Coding", runtime="openclaw", accent_color="#54E1FF", machine_id="mac-mini", home_path="~/Obsidian.Vaults/Kilroy/Angels/ada/"),
        Agent(agent_id="mabel", name="Mabel", emoji="🦢", role="Claude Code", runtime="claude-code", accent_color="#FFFFFF", machine_id="macbook-pro-16", home_path="~/Obsidian.Vaults/Kilroy/Angels/mabel/"),
        Agent(agent_id="maxine", name="Maxine", emoji="🐚", role="Intelligence", runtime="openclaw", accent_color="#F6AD55", machine_id="dev-machine", home_path="~/Obsidian.Vaults/Kilroy/Angels/maxine/"),
        Agent(agent_id="iris", name="Iris", emoji="🌈", role="Creative", runtime="openclaw", accent_color="#F687B3", machine_id="dev-machine", home_path="~/Obsidian.Vaults/Kilroy/Angels/iris/"),
        Agent(agent_id="goose", name="Goose", emoji="🪿", role="Coder", runtime="hermes", accent_color="#68D391", machine_id="windows-pc", home_path="~/Obsidian.Vaults/Kilroy/Angels/goose/"),
    ]
    db.add_all(agents)
    db.flush()

    status_rows = [
        AgentStatus(agent_id="stella", status="running", current_task="Routing Mission Control build plan", pid=4211, cpu_pct=12, mem_mb=842, runtime_state="active", daemon_version="0.1.0"),
        AgentStatus(agent_id="harriet", status="idle", current_task="Awaiting intelligence brief", pid=4212, cpu_pct=4, mem_mb=602, runtime_state="warm", daemon_version="0.1.0"),
        AgentStatus(agent_id="ada", status="running", current_task="Reviewing API schema", pid=4213, cpu_pct=18, mem_mb=912, runtime_state="active", daemon_version="0.1.0"),
        AgentStatus(agent_id="mabel", status="dormant", current_task="Session-only; available on invoke", runtime_state="available-on-invoke", daemon_version="session-only"),
        AgentStatus(agent_id="maxine", status="running", current_task="Research queue online", pid=5110, cpu_pct=8, mem_mb=654, runtime_state="active", daemon_version="0.1.0"),
        AgentStatus(agent_id="iris", status="running", current_task="Preparing visual direction", pid=5111, cpu_pct=9, mem_mb=768, runtime_state="active", daemon_version="0.1.0"),
        AgentStatus(agent_id="goose", status="running", current_task="Windows workstation standing by", pid=1919, cpu_pct=14, mem_mb=912, runtime_state="active", daemon_version="0.1.0"),
    ]
    db.add_all(status_rows)

    skills = [
        Skill(skill_id="orchestration-v3", name="Orchestration", version="v3", category="Coordination", description="Plans, delegates, monitors, and summarizes multi-agent work.", source_path="~/Splibit/skills/orchestration-v3/"),
        Skill(skill_id="agent-routing-v2", name="Agent Routing", version="v2", category="Coordination", description="Routes tasks to the correct specialist agent with context packets.", source_path="~/Splibit/skills/agent-routing-v2/"),
        Skill(skill_id="seo-audit-v2", name="SEO Audit", version="v2", category="SEO", description="Runs technical, content, and local SEO audits.", source_path="~/Splibit/skills/seo-audit-v2/"),
        Skill(skill_id="wordpress-dev-v1", name="WordPress Developer", version="v1", category="Coding", description="Elementor, WooCommerce, theme, plugin, and deployment workflow.", source_path="~/Splibit/skills/wordpress-dev-v1/"),
        Skill(skill_id="identity-curation-v1", name="Identity Curation", version="v1", category="Creative", description="Maintains IDENTITY.md and SOUL.md consistency.", source_path="~/Splibit/skills/identity-curation-v1/"),
        Skill(skill_id="infra-ops-v1", name="Infrastructure Ops", version="v1", category="Infrastructure", description="Operational checks, deployment logs, daemon status, and environment diagnostics.", source_path="~/Splibit/skills/infra-ops-v1/"),
    ]
    db.add_all(skills)
    db.flush()

    db.add_all([
        SkillInstallation(agent_id="stella", skill_id="orchestration-v3", installed_by="Kilroy", commit_hash="a1b2c3d"),
        SkillInstallation(agent_id="stella", skill_id="agent-routing-v2", installed_by="Kilroy", commit_hash="b2c3d4e"),
        SkillInstallation(agent_id="ada", skill_id="wordpress-dev-v1", installed_by="Kilroy", commit_hash="c3d4e5f"),
        SkillInstallation(agent_id="goose", skill_id="infra-ops-v1", installed_by="Kilroy", commit_hash="d4e5f6a"),
        SkillInstallation(agent_id="iris", skill_id="identity-curation-v1", installed_by="Kilroy", commit_hash="e5f6a7b"),
    ])

    injections = [
        SkillInjection(target_agent_id="stella", skill_id="seo-audit-v2", status="queued", dry_run_output="Pending dry-run preview", operator="Kilroy"),
        SkillInjection(target_agent_id="goose", skill_id="agent-routing-v2", status="dry_run", dry_run_output="Would copy 7 files to Goose skills folder and append IDENTITY.md entry.", operator="Kilroy"),
    ]
    db.add_all(injections)

    identity_files = []
    for agent in agents:
        identity_files.append(IdentityFile(agent_id=agent.agent_id, file_type="IDENTITY", current_version="v1.0.0", repo_path=f"splibit-identity/{agent.agent_id}/IDENTITY.md"))
        identity_files.append(IdentityFile(agent_id=agent.agent_id, file_type="SOUL", current_version="v1.0.0", repo_path=f"splibit-identity/{agent.agent_id}/SOUL.md"))
    db.add_all(identity_files)
    db.flush()
    db.add(IdentityCommit(identity_file_id=identity_files[0].id, version="v1.0.0", commit_hash="abc1234", message="Initial Stella identity import", diff_summary="+142/-0 lines", author="Kilroy"))

    db.add_all([
        Mission(mission_id="mission-control-v1", title="Mission Control v1", objective="Build the agent operations cockpit", status="active", commander_id="stella", priority="high", summary="Postgres-backed internal operations console."),
        KnowledgePack(pack_id="mission-control-architecture-v1", name="Mission Control Architecture", version="v1", category="Architecture", description="Architecture, schema, and build plan for Mission Control.", source_path="~/Splibit/knowledge/mission-control/"),
    ])

    db.add_all([
        ActivityLog(event_type="agent_start", agent_id="stella", description="Stella heartbeat received — CPU 12% MEM 842MB"),
        ActivityLog(event_type="agent_start", agent_id="iris", description="Iris came online on Dev Machine"),
        ActivityLog(event_type="skill_inject", agent_id="stella", description="Skill injection queued: seo-audit-v2 → Stella"),
        ActivityLog(event_type="identity_commit", agent_id="stella", description="Identity commit mirrored: Stella v1.0.0"),
    ])

    db.commit()
