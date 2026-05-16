import { ReactNode } from 'react';

export function Card({ title, children, action }: { title?: string; children: ReactNode; action?: ReactNode }) {
  return (
    <section className="glass-panel rounded-xl p-5">
      {(title || action) && (
        <div className="mb-4 flex items-center justify-between gap-3">
          {title && <h2 className="font-mono text-sm uppercase tracking-[0.18em] text-zinc-200">{title}</h2>}
          {action}
        </div>
      )}
      {children}
    </section>
  );
}
