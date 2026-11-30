import type { ReactNode } from 'react'
import { IconChevronLeft } from './Icons'

export function PageHeader({ title, right, back }: { title: string; right?: ReactNode; back?: boolean }) {
  return (
    <header className="pt-safe px-4">
      {back && (
        <button onClick={() => history.back()} className="flex items-center -ml-1.5 mt-2 text-mute" aria-label="Zurück">
          <IconChevronLeft size={26} /><span className="text-[15px]">Zurück</span>
        </button>
      )}
      <div className={`flex items-end justify-between gap-3 ${back ? 'pt-2' : 'pt-6'} pb-3`}>
        <h1 className="font-display text-[32px] leading-none font-bold tracking-tight">{title}</h1>
        {right}
      </div>
    </header>
  )
}

export function Section({ title, action, children }: { title: string; action?: ReactNode; children: ReactNode }) {
  return (
    <section className="mt-7 anim-rise">
      <div className="flex items-baseline justify-between px-4 mb-3">
        <h2 className="text-[20px] font-semibold tracking-tight">{title}</h2>
        {action}
      </div>
      {children}
    </section>
  )
}

export function Empty({ icon, title, text, children }: { icon: ReactNode; title: string; text: string; children?: ReactNode }) {
  return (
    <div className="flex flex-col items-center text-center px-10 py-16 anim-fade">
      <div className="w-16 h-16 rounded-full bg-s2 grid place-items-center text-mute mb-4">{icon}</div>
      <h3 className="text-lg font-semibold">{title}</h3>
      <p className="text-sm text-mute mt-1 leading-relaxed">{text}</p>
      {children && <div className="mt-5">{children}</div>}
    </div>
  )
}

export const btnPrimary = 'inline-flex items-center justify-center gap-2 rounded-full bg-fg text-black font-semibold px-5 py-2.5 text-[15px]'
export const btnSecondary = 'inline-flex items-center justify-center gap-2 rounded-full bg-s3 text-fg font-medium px-5 py-2.5 text-[15px]'
