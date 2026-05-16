import { useEffect, useState } from 'react';
import { Sidebar } from './components/Sidebar';
import { getDashboard, Dashboard as DashboardType } from './lib/api';
import { Overview } from './features/Dashboard';
import { ActivityPage, AgentsPage, InjectionsPage, MachinesPage, PlaceholderPage, SkillsPage } from './features/Pages';

export default function App() {
  const [active, setActive] = useState('overview');
  const [data, setData] = useState<DashboardType | null>(null);
  const [error, setError] = useState<string | null>(null);

  async function load() {
    try {
      setData(await getDashboard());
      setError(null);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Unknown error');
    }
  }

  useEffect(() => {
    load();
    const id = window.setInterval(load, 15000);
    return () => window.clearInterval(id);
  }, []);

  return (
    <div className="flex min-h-screen gap-4 p-4">
      <Sidebar active={active} setActive={setActive} />
      <main className="min-w-0 flex-1">
        <header className="glass-panel mb-4 flex items-center justify-between rounded-2xl px-6 py-4">
          <div>
            <div className="gold-text font-mono text-2xl uppercase tracking-[0.3em]">Mission Control</div>
            <div className="mt-1 font-mono text-xs uppercase tracking-[0.2em] text-dim">Splibit Workspace · Postgres Backend</div>
          </div>
          <div className="flex items-center gap-3 rounded-full border border-line bg-black/30 px-4 py-2 font-mono text-sm"><span className="flex h-8 w-8 items-center justify-center rounded-full border border-line">K</span><span>Operator<br /><b>Kilroy</b></span></div>
        </header>

        {error && <div className="mb-4 rounded-xl border border-red-500/40 bg-red-500/10 p-4 text-red-200">{error}</div>}
        {!data ? <div className="glass-panel rounded-xl p-10 text-center neon-text">Loading Mission Control…</div> : (
          <>
            {active === 'overview' && <Overview {...data} reload={load} />}
            {active === 'agents' && <AgentsPage agents={data.agents} />}
            {active === 'skills' && <SkillsPage skills={data.skills} />}
            {active === 'injections' && <InjectionsPage injections={data.injections} />}
            {active === 'machines' && <MachinesPage machines={data.machines} />}
            {active === 'activity' && <ActivityPage activity={data.activity} />}
            {active === 'identity' && <PlaceholderPage title="Identity / Soul Editor" />}
            {active === 'terminal' && <PlaceholderPage title="Mission Terminal" />}
          </>
        )}
      </main>
    </div>
  );
}
