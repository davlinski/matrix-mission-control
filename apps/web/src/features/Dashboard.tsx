import type { ReactNode } from 'react';
import { Activity, Agent, Injection, Machine, Skill, createInjection } from '../lib/api';
import { Card } from '../components/Card';
import { Bot, CheckCircle2, Clock, Cpu, Database, Play, Shield, TerminalSquare, Zap } from 'lucide-react';

function fmtAgo(value?: string) {
  if (!value) return 'unknown';
  const delta = Math.max(0, Date.now() - new Date(value).getTime());
  const seconds = Math.floor(delta / 1000);
  if (seconds < 60) return `${seconds}s ago`;
  const minutes = Math.floor(seconds / 60);
  if (minutes < 60) return `${minutes}m ago`;
  return `${Math.floor(minutes / 60)}h ago`;
}

export function Overview({ agents, skills, injections, activity, machines, reload }: { agents: Agent[]; skills: Skill[]; injections: Injection[]; activity: Activity[]; machines: Machine[]; reload: () => void }) {
  const running = agents.filter(a => a.status?.status === 'running').length;
  const dormant = agents.filter(a => a.status?.status === 'dormant').length;
  const idle = agents.filter(a => a.status?.status === 'idle').length;

  async function quickDryRun() {
    const agent = agents[0]?.agent_id;
    const skill = skills.find(s => s.skill_id === 'seo-audit-v2')?.skill_id ?? skills[0]?.skill_id;
    if (agent && skill) {
      await createInjection(agent, skill);
      reload();
    }
  }

  return (
    <div className="space-y-4">
      <div className="grid grid-cols-1 gap-4 xl:grid-cols-[1fr_360px]">
        <section className="glass-panel matrix-grid relative min-h-[390px] overflow-hidden rounded-xl p-6">
          <div className="absolute inset-0 bg-gradient-to-r from-black/65 via-black/25 to-black/70" />
          <div className="relative z-10 flex h-full flex-col justify-between">
            <div>
              <div className="font-mono text-xs uppercase tracking-[0.25em] text-matrix">Skill Loading Chamber</div>
              <h1 className="mt-3 text-4xl font-bold tracking-tight">Mission Control</h1>
              <p className="mt-3 max-w-xl text-zinc-300">Agent identities, souls, skills, daemons, missions, and command queues — now backed by Postgres instead of Airtable.</p>
            </div>
            <div className="grid max-w-3xl grid-cols-2 gap-3 md:grid-cols-4">
              <Metric label="Active Agents" value={`${running}/${agents.length}`} icon={<Bot />} />
              <Metric label="Skills" value={skills.length.toString()} icon={<Database />} />
              <Metric label="Machines" value={machines.length.toString()} icon={<Cpu />} />
              <Metric label="Pending Ops" value={injections.filter(i => !['complete', 'failed'].includes(i.status)).length.toString()} icon={<Zap />} />
            </div>
          </div>
          <div className="absolute left-1/2 top-16 h-52 w-52 -translate-x-1/2 rounded-full border border-matrix/40 bg-matrix/5 shadow-glow" />
          <div className="absolute bottom-6 left-1/2 h-24 w-56 -translate-x-1/2 rounded-[50%] border border-angel/40 bg-black/60 shadow-gold" />
          <div className="absolute bottom-20 left-1/2 h-44 w-28 -translate-x-1/2 rounded-t-full border border-line bg-black/80 shadow-2xl" />
        </section>

        <Card title="Agent Fleet Status">
          <div className="mb-4 flex items-end gap-3">
            <div className="font-mono text-5xl text-zinc-100">{running} / {agents.length}</div>
            <div className="mb-2 neon-text font-mono uppercase">active</div>
          </div>
          <div className="mb-4 flex h-3 overflow-hidden rounded-full bg-white/10">
            <div className="bg-matrix" style={{ width: `${(running / agents.length) * 100}%` }} />
            <div className="bg-angel" style={{ width: `${(idle / agents.length) * 100}%` }} />
            <div className="bg-zinc-500" style={{ width: `${(dormant / agents.length) * 100}%` }} />
          </div>
          <div className="grid grid-cols-3 gap-3 font-mono text-xs uppercase text-dim">
            <span><b className="neon-text block text-lg">{running}</b>Running</span>
            <span><b className="gold-text block text-lg">{idle}</b>Idle</span>
            <span><b className="block text-lg text-zinc-400">{dormant}</b>Dormant</span>
          </div>
        </Card>
      </div>

      <div className="grid grid-cols-1 gap-4 xl:grid-cols-[1fr_360px]">
        <div className="grid grid-cols-1 gap-4 lg:grid-cols-3">
          <Card title="Pending Injections" action={<span className="rounded-full bg-angel/20 px-2 py-1 font-mono text-xs text-angel">{injections.length}</span>}>
            <div className="space-y-3">
              {injections.slice(0, 4).map(i => <Row key={i.id} title={`${i.skill_id} → ${i.target_agent_id}`} subtitle={fmtAgo(i.requested_at)} status={i.status} />)}
            </div>
          </Card>
          <Card title="Skill Library">
            <div className="text-5xl font-mono">{skills.length}</div>
            <div className="mt-4 space-y-2">
              {Object.entries(skills.reduce<Record<string, number>>((acc, s) => ({ ...acc, [s.category]: (acc[s.category] ?? 0) + 1 }), {})).map(([k, v]) => (
                <div key={k} className="flex justify-between border-b border-line pb-1 text-sm"><span className="text-dim">{k}</span><span>{v}</span></div>
              ))}
            </div>
          </Card>
          <Card title="Quick Actions">
            <div className="grid grid-cols-2 gap-3">
              <ActionButton icon={<Zap />} label="Inject Skill" onClick={quickDryRun} />
              <ActionButton icon={<Shield />} label="Edit Identity" />
              <ActionButton icon={<TerminalSquare />} label="Open Terminal" />
              <ActionButton icon={<Play />} label="Health Check" />
            </div>
          </Card>
        </div>
        <Card title="Live Heartbeats">
          <div className="space-y-3">
            {agents.map(a => (
              <div key={a.agent_id} className="flex items-center justify-between border-b border-line pb-3 last:border-0">
                <div className="flex items-center gap-3"><span className="text-xl">{a.emoji}</span><div><div className="font-semibold uppercase tracking-wide">{a.name}</div><div className="text-xs text-dim">{a.role}</div></div></div>
                <div className="text-right font-mono text-xs"><div className={a.status?.status === 'running' ? 'neon-text' : a.status?.status === 'idle' ? 'gold-text' : 'text-zinc-400'}>{a.status?.status ?? 'unknown'}</div><div className="text-dim">{fmtAgo(a.status?.last_seen_at)}</div></div>
              </div>
            ))}
          </div>
        </Card>
      </div>

      <div className="grid grid-cols-1 gap-4 xl:grid-cols-[1fr_360px]">
        <Card title="Mission Control Feed" action={<span className="neon-text font-mono text-xs">● LIVE</span>}>
          <div className="h-44 overflow-auto rounded-lg bg-black/45 p-4 font-mono text-sm">
            {activity.map(item => <div key={item.id} className="mb-2"><span className="neon-text">{new Date(item.timestamp).toLocaleTimeString()}</span> <span className="text-angel">[{item.agent_id ?? 'SYSTEM'}]</span> <span className="text-zinc-300">{item.description}</span></div>)}
          </div>
        </Card>
        <Card title="Recent Activity">
          <div className="space-y-3">
            {activity.slice(0, 5).map(item => <Row key={item.id} title={item.description} subtitle={fmtAgo(item.timestamp)} status={item.event_type} />)}
          </div>
        </Card>
      </div>
    </div>
  );
}

function Metric({ label, value, icon }: { label: string; value: string; icon: ReactNode }) {
  return <div className="rounded-xl border border-line bg-black/45 p-4"><div className="mb-3 text-angel">{icon}</div><div className="font-mono text-3xl">{value}</div><div className="mt-1 font-mono text-xs uppercase tracking-[0.15em] text-dim">{label}</div></div>;
}

function Row({ title, subtitle, status }: { title: string; subtitle: string; status: string }) {
  return <div className="flex items-center justify-between gap-3 border-b border-line pb-3 last:border-0"><div><div className="text-sm text-zinc-100">{title}</div><div className="text-xs text-dim">{subtitle}</div></div><span className="font-mono text-xs uppercase text-angel">{status}</span></div>;
}

function ActionButton({ icon, label, onClick }: { icon: ReactNode; label: string; onClick?: () => void }) {
  return <button onClick={onClick} className="rounded-lg border border-line bg-black/30 p-4 text-center hover:border-angel/50 hover:bg-angel/10"><div className="mx-auto mb-2 flex justify-center text-angel">{icon}</div><div className="font-mono text-xs uppercase tracking-[0.12em]">{label}</div></button>;
}
