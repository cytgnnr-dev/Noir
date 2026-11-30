import { IconPlus, IconShare } from './Icons'
import { isIOS, isStandalone } from '../lib/ui'

export function InstallGuide() {
  if (isStandalone())
    return <p className="text-sm text-mute">NOIR ist bereits als App installiert. 🎉</p>
  const ios = isIOS()
  const steps = ios
    ? [
        <>Öffne diesen Link in <b>Safari</b> (in Chrome auf dem iPhone geht es über das Teilen-Menü ebenfalls ab iOS 16.4).</>,
        <>Tippe unten in der Leiste auf <b>Teilen</b> <IconShare size={16} className="inline -mt-1" />.</>,
        <>Scrolle nach unten und wähle <b>„Zum Home-Bildschirm“</b> <IconPlus size={16} className="inline -mt-1" />.</>,
        <>Achte darauf, dass <b>„Als Web-App öffnen“</b> aktiviert ist (falls angezeigt), und tippe auf <b>Hinzufügen</b>.</>,
        <>Starte NOIR ab jetzt über das Icon auf deinem Home-Bildschirm – im Vollbild, ohne Safari-Leisten.</>,
      ]
    : [
        <>Android (Chrome): Menü <b>⋮</b> → <b>„App installieren“</b> bzw. „Zum Startbildschirm hinzufügen“.</>,
        <>Desktop (Chrome/Edge): Installieren-Symbol rechts in der Adressleiste anklicken.</>,
        <>Danach startet NOIR wie eine eigene App.</>,
      ]
  return (
    <div className="space-y-4">
      <ol className="space-y-3">
        {steps.map((s, i) => (
          <li key={i} className="flex gap-3 text-[15px] leading-snug">
            <span className="shrink-0 w-6 h-6 rounded-full bg-s3 grid place-items-center text-xs text-accent">{i + 1}</span>
            <span>{s}</span>
          </li>
        ))}
      </ol>
      <p className="text-xs text-mute leading-relaxed">
        Wichtig: Deine Musik wird nur in der installierten App bzw. dem Browser gespeichert, in dem du sie importierst.
        Safari und die Home-Bildschirm-App haben getrennte Speicher – importiere deine Musik daher erst nach der Installation in der App.
      </p>
    </div>
  )
}
