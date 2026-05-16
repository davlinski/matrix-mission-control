import { Activity, Bot, Braces, Cpu, DatabaseZap, Home, Shield, TerminalSquare, Zap } from 'lucide-react';

const nav = [
  { key: 'overview', label: 'Overview', icon: Home },
  { key: 'agents', label: 'Agents', icon: Bot },
  { key: 'skills', label: 'Skills', icon: Braces },
  { key: 'injections', label: 'Injections', icon: Zap },
  { key: 'machines', label: 'Machines', icon: Cpu },
  { key: 'activity', label: 'Activity Log', icon: Activity },
  { key: 'identity', label: 'Identities', icon: Shield },
  { key: 'terminal', label: 'Terminal', icon: TerminalSquare },
];

export function Sidebar({ active, setActive }: { active: string; setActive: (key: string) => void }) {
  return (
    <aside className="glass-panel flex h-full w-64 flex-col rounded-2xl p-4">
      <div className="mb-8 border-b border-line pb-6 text-center">
        <div className="mx-auto mb-3 flex h-14 w-14 items-center justify-center rounded-full border border-angel/50 bg-angel/10 shadow-gold">
          <DatabaseZap className="text-angel" />
        </div>
        <div className="gold-text font-serif text-lg tracking-[0.2em]">KILROY'S ANGELS</div>
        <div className="mt-1 font-mono text-[10px] uppercase tracking-[0.25em] text-dim">Mission Control</div>
      </div>
      <nav className="space-y-2">
        {nav.map((item) => {
          const Icon = item.icon;
          const selected = active === item.key;
          return (
            <button
              key={item.key}
              onClick={() => setActive(item.key)}
              className={`flex w-full items-center gap-3 rounded-lg border px-4 py-3 text-left font-mono text-sm uppercase tracking-[0.12em] transition ${
                selected
                  ? 'border-angel/40 bg-angel/10 text-angel shadow-gold'
                  : 'border-transparent text-zinc-300 hover:border-line hover:bg-white/5'
              }`}
            >
              <Icon size={18} />
              {item.label}
            </button>
          );
        })}
      </nav>
      <div className="mt-auto rounded-xl border border-line bg-black/30 p-4 font-mono text-xs">
        <div className="mb-2 neon-text">● ALL SYSTEMS NOMINAL</div>
        <div className="text-dim">Uptime</div>
        <div>27d 14h 22m</div>
      </div>
    </aside>
  );
}
