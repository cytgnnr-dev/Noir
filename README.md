# NOIR – private Offline-Musik-App (PWA)

React 19 · TypeScript · Vite 6 · Tailwind 4 · IndexedDB · Service Worker (Workbox) · HTMLAudioElement · Web Audio API.
Kein Backend, kein Konto, kein Tracking. Jede Person hat ihre eigene lokale Bibliothek auf ihrem Gerät.

## Entwicklung
```bash
npm install
npm run dev        # http://localhost:5173
npm run build      # Ergebnis in dist/ (statisch, überall hostbar)
npm run preview    # Build lokal testen
node scripts/icons.mjs   # App-Icons + iOS-Startbildschirme neu erzeugen
```

## Deployment (kostenlos)

**Aktuell live:** https://cytgnnr-dev.github.io/Noir/ (GitHub Pages, Quelle: Branch `gh-pages`). Jeder Push auf `main` baut und veröffentlicht automatisch (`.github/workflows/pages.yml`).

Die App ist rein statisch (`dist/`). Variante A ist empfohlen, weil jede Änderung automatisch online geht.

**A) GitHub + Vercel**
1. Repo auf GitHub (privat geht) mit diesem Projekt.
2. https://vercel.com → „Sign up with GitHub“ (Hobby-Plan, kostenlos).
3. „Add New… → Project“ → Repo importieren. Vercel erkennt Vite automatisch (Build: `npm run build`, Output: `dist`).
4. „Deploy“. Danach: Settings → Domains → Name z. B. `noir-music.vercel.app` setzen (falls frei).

**B) Ohne Git: Cloudflare Pages / Netlify Drop**
`dist/` per Drag & Drop hochladen (Cloudflare: Workers & Pages → Create → Pages → Upload assets; Netlify: app.netlify.com/drop + Konto anlegen, sonst wird die Seite nach 1 h gelöscht).

HTTPS ist Pflicht (Service Worker) – alle genannten Anbieter liefern das automatisch.

## Auf dem iPhone installieren
1. Link in **Safari** öffnen.
2. **Teilen** → **„Zum Home-Bildschirm“** → (ggf. „Als Web-App öffnen“ an) → **Hinzufügen**.
3. NOIR ab jetzt nur über das Icon starten. **Musik erst in der installierten App importieren** – Safari und Home-Bildschirm-App haben auf iOS getrennte Speicher.

Die Anleitung steht auch in der App (Home-Banner und Einstellungen).

## Musik hinzufügen
- **Bibliothek → Dateien**: öffnet die Dateien-App (Downloads, iCloud Drive …), Mehrfachauswahl möglich.
- **Bibliothek → Video**: öffnet die Galerie; von Videos (MP4/MOV) wird nur der Ton abgespielt. Titel/Künstler danach über „…“ → „Titel & Künstler ändern“ anpassen.
- Formate: MP3, M4A/AAC, WAV, FLAC (iOS Safari spielt FLAC ab iOS 11), AIFF; OGG/Opus je nach Browser. Nicht abspielbare Formate werden beim Import gemeldet.
- Titel, Künstler, Album, Jahr, Tracknummer und Cover werden aus den Tags gelesen (ID3, Vorbis, MP4). Ohne Tags: aus dem Dateinamen „Künstler - Titel“.
- Duplikate (gleicher Name, Größe, Datum) werden übersprungen.
- Desktop: Drag & Drop ins Fenster oder ganzen Ordner importieren.
- Woher die Dateien kommen: eigene CDs/Downloads, DRM-freie Käufe (z. B. Bandcamp, Qobuz, 7digital, Amazon MP3), Creative-Commons-Musik (Jamendo, Free Music Archive). Titel aus Apple Music/Spotify/Tidal sind DRM-geschützt und können nicht importiert werden.

## Offline-Funktionen
| Was | Offline? |
|---|---|
| Importierte Songs, Cover, Metadaten | ✅ vollständig in IndexedDB |
| Playlists, Favoriten, „Zuletzt gehört“, Suchverlauf, letzter Wiedergabepunkt | ✅ automatisch lokal gespeichert |
| App selbst (HTML/JS/CSS/Icons) | ✅ per Service Worker gecacht, startet im Flugmodus |
| Jamendo-Songs mit erlaubtem Download | ✅ nach „Offline speichern“ |
| iTunes-Hörproben, Jamendo-Streams | ❌ nur online, werden nicht gespeichert |

Speicher: Einstellungen → Speicher zeigt Belegung, größte Dateien und Löschen. NOIR fragt `navigator.storage.persist()` an.

## Musikquellen (Recherche)
| Anbieter | Suche | Volle Wiedergabe | Offline-Speicherung | Kosten/Schlüssel |
|---|---|---|---|---|
| **Deezer API** (eingebaut, per JSONP) | ✅ >100 Mio. Titel | ❌ nur 30-s-Hörproben | ❌ | kostenlos, kein Schlüssel |
| **Apple iTunes Search API** (eingebaut) | ✅ | ❌ nur 30-s-Hörproben | ❌ | kostenlos, kein Schlüssel |
| **Jamendo API** (eingebaut, optional) | ✅ | ✅ (CC-Musik) | ✅ wenn Künstler Download erlaubt | kostenlos, Client-ID nötig |
| Spotify Web API | ✅ | ❌ (nur mit Premium im Spotify-SDK, nicht auf iOS-Web) | ❌ | Konto nötig |
| Apple Music (MusicKit JS) | ✅ | nur mit Abo, DRM | ❌ | Apple-Developer 99 $/Jahr |
| Tidal / YouTube | – | ❌ für Fremd-Apps | ❌ | – |

NOIR umgeht keine DRM- oder Downloadsperren. Neue Quellen: `src/lib/providers/` – Interface `MusicProvider` implementieren und in `index.ts` registrieren.

## API-Schlüssel
- **Keiner zwingend nötig.**
- Optional **Jamendo Client-ID** (kostenlos): https://devportal.jamendo.com → Konto → „Create App“ → Client-ID. Entweder in der App unter Einstellungen → Musikquellen eintragen (nur auf diesem Gerät) oder beim Hosting als Umgebungsvariable `VITE_JAMENDO_CLIENT_ID` setzen (gilt dann für alle). Hinweis: Die Jamendo-Anbindung ist nach API-Doku gebaut, konnte in der Build-Umgebung aber nicht live getestet werden.

## Grenzen von iOS-PWAs (ehrlich)
- **Hintergrundwiedergabe**: Läuft bei gesperrtem Bildschirm in der Regel weiter, Steuerung über Sperrbildschirm/Kontrollzentrum, AirPods und Bluetooth via Media Session API (iOS 15+). Apple garantiert das für Web-Apps aber nicht; der automatische Wechsel zum nächsten Song im Hintergrund kann je nach iOS-Version aussetzen.
- **Equalizer** nutzt Web Audio. Auf iOS kann das die Hintergrundwiedergabe stören → standardmäßig aus, Hinweis in der App. Wirkt nur auf lokale Dateien.
- **Speicher**: Home-Bildschirm-Apps sind von Safaris 7-Tage-Löschregel ausgenommen. Bei sehr knappem Gerätespeicher kann iOS Website-Daten trotzdem löschen → Originaldateien aufbewahren.
- **Kein Lautstärkeregler** in der App: iOS erlaubt Web-Apps keine Lautstärkesteuerung (Hardware-Tasten nutzen).
- **Kein Zugriff auf die Apple-Music-Mediathek** des iPhones (nur Dateien-App).
- **Gemeinsame Playlists** sind ohne Server nicht möglich; die App ist vorbereitet, aber standardmäßig privat.

## Tests
Automatisch getestet (Playwright/Chromium, iPhone-14-Pro-Emulation, 37/37 bestanden): Suche (gemockte iTunes-Antwort), Hörprobe, Playlist aus Suche, Suchverlauf, Import MP3/WAV/FLAC inkl. Tags + Cover, Ablehnung Nicht-Audio, Duplikate, Sortierung, Tabs, Wiedergabe, automatischer Songwechsel, Weiter/Shuffle/Repeat, Warteschlange, EQ, Playlist hinzufügen/verschieben/entfernen/umbenennen/Cover, Favoriten, Wiedergabepunkt, Neustart, Offline-Start aus Service-Worker-Cache, Offline-Wiedergabe, Löschen.

**Nicht automatisierbar, auf echtem iPhone zu prüfen:** Installation „Zum Home-Bildschirm“, Hintergrundwiedergabe/Sperrbildschirm, AirPods/Bluetooth-Tasten, echter Flugmodus, Import aus der Dateien-App.
