import { Activity, Agent, Injection, Machine, Skill } from '../lib/api';
import { Card } from '../components/Card';

export function AgentsPage({ agents }: { agents: Agent[] }) {
  return <div className="grid grid-cols-1 gap-4 lg:grid-cols-2 xl:grid-cols-3">{agents.map(a => <Card key={a.agent_id}><div className="flex items-start gap-4"><div className="flex h-16 w-16 items-center justify-center rounded-full border border-line bg-black/40 text-3xl">{a.emoji}</div><div className="flex-1"><h2 className="text-2xl font-bold">{a.name}</h2><div className="text-dim">{a.role} · {a.runtime}</div><div className="mt-3 rounded-lg border border-line bg-black/30 p-3 font-mono text-xs"><div>{a.machine?.name ?? 'No machine'}</div><div className={a.status?.status === 'running' ? 'neon-text' : 'gold-text'}>{a.status?.status ?? 'unknown'}</div><div className="text-dim">{a.status?.current_task}</div></div></div></div></Card>)}</div>;
}

export function SkillsPage({ skills }: { skills: Skill[] }) {
  return <div className="grid grid-cols-1 gap-4 lg:grid-cols-2 xl:grid-cols-3">{skills.map(s => <Card key={s.skill_id} title={s.category}><h2 className="text-2xl font-bold">{s.name} <span className="gold-text font-mono text-sm">{s.version}</span></h2><p className="mt-3 text-sm text-zinc-300">{s.description}</p><div className="mt-4 rounded-lg bg-black/30 p-3 font-mono text-xs text-dim">{s.source_path}</div></Card>)}</div>;
}

export function InjectionsPage({ injections }: { injections: Injection[] }) {
  return <Card title="Injection Queue"><div className="overflow-hidden rounded-lg border border-line"><table className="w-full text-left text-sm"><thead className="bg-white/5 font-mono uppercase text-dim"><tr><th className="p-3">ID</th><th>Agent</th><th>Skill</th><th>Status</th><th>Preview</th></tr></thead><tbody>{injections.map(i => <tr key={i.id} className="border-t border-line"><td className="p-3 font-mono">#{i.id}</td><td>{i.target_agent_id}</td><td>{i.skill_id}</td><td className="gold-text font-mono uppercase">{i.status}</td><td className="max-w-md truncate text-dim">{i.dry_run_output}</td></tr>)}</tbody></table></div></Card>;
}

export function MachinesPage({ machines }: { machines: Machine[] }) {
  return <div className="grid grid-cols-1 gap-4 lg:grid-cols-2">{machines.map(m => <Card key={m.machine_id} title={m.os ?? 'Machine'}><div className="flex items-center justify-between"><div><h2 className="text-2xl font-bold">{m.name}</h2><div className="text-dim">{m.hostname}</div><div className="mt-3 font-mono text-xs text-dim">{m.tailscale_name}</div></div><div className={m.is_online ? 'neon-text font-mono' : 'text-zinc-500 font-mono'}>{m.is_online ? 'ONLINE' : 'OFFLINE'}</div></div></Card>)}</div>;
}

export function ActivityPage({ activity }: { activity: Activity[] }) {
  return <Card title="Activity Log"><div className="space-y-2 font-mono text-sm">{activity.map(a => <div className="rounded-lg border border-line bg-black/30 p-3" key={a.id}><span className="text-angel">{a.event_type}</span> <span className="text-dim">{new Date(a.timestamp).toLocaleString()}</span><div>{a.description}</div></div>)}</div></Card>;
}

export function PlaceholderPage({ title }: { title: string }) {
  return <Card title={title}><div className="py-20 text-center"><div className="gold-text text-3xl font-bold">{title}</div><p className="mt-3 text-dim">Scaffolded route. Wire this into the next module when ready.</p></div></Card>;
}
