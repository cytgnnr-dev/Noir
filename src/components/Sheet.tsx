import { useEffect, type ReactNode } from 'react'
import { createPortal } from 'react-dom'

export function Sheet({ onClose, children, title, tall }: { onClose: () => void; children: ReactNode; title?: string; tall?: boolean }) {
  useEffect(() => {
    const k = (e: KeyboardEvent) => e.key === 'Escape' && onClose()
    window.addEventListener('keydown', k)
    return () => window.removeEventListener('keydown', k)
  }, [onClose])
  // Portal: Sheets dürfen nicht im Stacking-Context der animierten Seite landen
  return createPortal(
    <div className="fixed inset-0 z-50" role="dialog" aria-modal="true" aria-label={title}>
      <div className="absolute inset-0 bg-black/60 backdrop-blur-sm anim-fade" onClick={onClose} />
      <div className={`absolute inset-x-0 bottom-0 mx-auto max-w-xl bg-s2 rounded-t-3xl border-t border-line anim-up flex flex-col ${tall ? 'h-[88vh]' : 'max-h-[85vh]'}`}
        style={{ paddingBottom: 'calc(var(--sab) + 12px)' }}>
        <div className="mx-auto mt-2.5 mb-1 h-1.5 w-10 rounded-full bg-white/20 shrink-0" />
        {title && <h2 className="px-5 pt-2 pb-3 text-lg font-semibold shrink-0">{title}</h2>}
        <div className="overflow-y-auto overscroll-contain flex-1 no-scrollbar">{children}</div>
      </div>
    </div>,
    document.body,
  )
}

export function SheetButton({ icon, label, onClick, danger, disabled, hint }: {
  icon: ReactNode; label: string; onClick: () => void; danger?: boolean; disabled?: boolean; hint?: string
}) {
  return (
    <button onClick={onClick} disabled={disabled}
      className={`w-full flex items-center gap-4 px-5 py-3.5 text-left active:bg-white/5 disabled:opacity-35 ${danger ? 'text-danger' : ''}`}>
      <span className="w-6 h-6 grid place-items-center opacity-90">{icon}</span>
      <span className="flex-1">
        <span className="block text-[15px]">{label}</span>
        {hint && <span className="block text-xs text-mute mt-0.5">{hint}</span>}
      </span>
    </button>
  )
}
