const API_BASE = import.meta.env.VITE_API_BASE_URL ?? 'http://localhost:8000';

export type Machine = {
  machine_id: string;
  name: string;
  hostname?: string;
  os?: string;
  tailscale_name?: string;
  ip_address?: string;
  location?: string;
  is_online: boolean;
  last_seen_at?: string;
  daemon_version?: string;
};

export type AgentStatus = {
  agent_id: string;
  status: string;
  current_task?: string;
  cpu_pct?: number;
  mem_mb?: number;
  last_seen_at: string;
  daemon_version?: string;
  runtime_state?: string;
};

export type Agent = {
  agent_id: string;
  name: string;
  emoji: string;
  role: string;
  runtime: string;
  accent_color: string;
  home_path?: string;
  is_active: boolean;
  machine_id?: string;
  machine?: Machine;
  status?: AgentStatus;
};

export type Skill = {
  skill_id: string;
  name: string;
  version: string;
  category: string;
  description?: string;
  source_path?: string;
};

export type Injection = {
  id: number;
  target_agent_id: string;
  skill_id: string;
  status: string;
  dry_run_output?: string;
  actual_output?: string;
  operator: string;
  requested_at: string;
  completed_at?: string;
};

export type Activity = {
  id: number;
  event_type: string;
  agent_id?: string;
  description: string;
  metadata_json?: string;
  timestamp: string;
};

export type Dashboard = {
  agents: Agent[];
  skills: Skill[];
  injections: Injection[];
  activity: Activity[];
  machines: Machine[];
};

export async function getDashboard(): Promise<Dashboard> {
  const res = await fetch(`${API_BASE}/api/dashboard`);
  if (!res.ok) throw new Error('Unable to load dashboard');
  return res.json();
}

export async function createInjection(target_agent_id: string, skill_id: string): Promise<Injection> {
  const res = await fetch(`${API_BASE}/api/injections`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ target_agent_id, skill_id, operator: 'Kilroy', dry_run: true }),
  });
  if (!res.ok) throw new Error('Unable to create injection');
  return res.json();
}
