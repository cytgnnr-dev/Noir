# Top5Studio

Findet **echte, existierende Videoclips** im Internet, lässt dich fünf davon freigeben und schneidet daraus automatisch ein fertiges vertikales Top‑5‑Video (**2160x3840, 60 fps, H.264/AAC, MP4**) für TikTok, YouTube Shorts und Instagram Reels.
Es werden keine Szenen, KI‑Videos oder Animationen erzeugt – das Bildmaterial ist ausschließlich das Original‑Footage.

## Ablauf

1. Thema eingeben (z. B. `Top 5 Craziest Knockouts`)
2. **FIND VIDEOS** – Suche in allen konfigurierten Quellen, Bewertung, Vorauswahl der 5 besten
3. Gefundene Clips prüfen (Vorschaubild, Quelle, Aufrufe/Likes, Lizenz, Begründung, Link zum Original)
4. Fünf Clips auswählen/umsortieren, Label und Sprechertext optional anpassen
5. **CREATE VIDEO**
6. Fertiges MP4 + Vorschau + `credits.txt` / `sources.json` (Quellen & Lizenzen)

## Installation

Voraussetzungen: Python 3.10+, **ffmpeg** (mit libass, libx264 – Standard bei den üblichen Builds).

```bash
cd top5studio
pip install -r requirements.txt
cp .env.example .env      # Schlüssel eintragen (alle optional)
python app.py             # -> http://127.0.0.1:8000
```

## Quellen

| Quelle | Wie | Nötig |
|---|---|---|
| Offenes Web (TikTok, YouTube, Instagram, Reddit, X …) | Claude sucht mit Web‑Suche nach konkreten Clip‑URLs; **jede URL wird danach mit yt‑dlp geöffnet und nur behalten, wenn das Video wirklich existiert** | Anthropic‑Zugang: `ant auth login` oder `ANTHROPIC_API_KEY` |
| YouTube | offizielle YouTube Data API v3 (Aufrufe, Likes, Lizenz) | `YOUTUBE_API_KEY` |
| Reddit | offizielle API (oder öffentliche JSON‑Endpunkte), Themen‑Subreddits; verlinkte Originalquelle wird erkannt | optional `REDDIT_CLIENT_ID/SECRET` |
| Wikimedia Commons | frei lizenziertes Footage mit maschinenlesbarer Lizenz | `TOP5_CONTACT` (E‑Mail/Website, von Wikimedia verlangt) |
| Internet Archive | Filme/Clips, CC/Public‑Domain erkannt | – |
| Eigene URL | beliebiger Link (TikTok, Instagram, …) im Feld „Add URL“ | – |
| Eigene Datei | Upload | – |

TikTok und Instagram haben keine öffentliche Such‑API; dort findet die Web‑Suche die Clips, oder du fügst Links direkt ein.

Mit Anthropic‑Zugang bewertet Claude zusätzlich jeden Kandidaten (passt zum Thema? Unterhaltungswert 1–10, Label, Sprechertext nur aus den Metadaten). Ohne Zugang wird nur heuristisch bewertet (Thema‑Relevanz, Engagement, Cliplänge, Ausschlusswörter wie „interview“) – das ist spürbar ungenauer. **Bewertet werden Metadaten, nicht das Bild selbst** – deshalb vor dem Rendern die Clips über „open original“ ansehen.

## Rechte – was heruntergeladen wird

* **REUSABLE** (Creative Commons / Public Domain): wird automatisch geladen, Urheber + Lizenz werden im Video eingeblendet und in `credits.txt` aufgeführt.
* **PERMISSION NEEDED** (alles andere, z. B. normale TikTok/YouTube/Reddit‑Uploads): wird **nur** geladen, wenn du pro Clip bestätigst, die Erlaubnis des Rechteinhabers zu haben. Ohne Haken lehnt der Server den Render ab (HTTP 403).
* Eigene Uploads: du bestätigst, die Rechte zu besitzen.
* Es werden keine Logins, Cookies, DRM oder Paywalls umgangen. Hinweis: Die Nutzungsbedingungen mancher Plattformen (z. B. YouTube) erlauben Downloads nur über deren eigene Funktionen – das gilt auch bei vorhandener Erlaubnis des Urhebers. Im Zweifel die Datei vom Urheber direkt geben lassen und hochladen.
* Option „only openly licensed clips“ beschränkt die Suche auf wiederverwendbares Material.

## Schnitt (automatisch)

Layout nach dem gängigen „Ranking“-Format: Titel oben mit blau hervorgehobenem Thema, Rangliste 1–5 links (Gold/Silber/Bronze), deren Labels beim jeweiligen Clip erscheinen, Footage mittig auf unscharfer Kopie von sich selbst (Hochformat‑Clips füllen das ganze Bild).

* 2160x3840 (4K), 60 fps, 35–60 s, Countdown #5 → #1
* schnelle Intro‑Schnitte (Highlights von #4–#1), große animierte Rang‑Einblendung
* automatische Wahl des spannendsten Ausschnitts je Clip (Audio‑Energie: Jubel, Aufprall, Lachen) – oder eigene Startsekunde
* dynamischer Zoom (langsamer Push‑in + Punch‑in auf den Höhepunkt), Weißblitz + Whoosh an jedem Schnitt
* Zeitlupen‑Replay, wenn ein Clip zu kurz ist
* englischer KI‑Sprecher (ElevenLabs mit Key, sonst Microsoft‑Edge‑Neural‑Stimmen gratis, offline‑Fallback flite)
* animierte Wort‑für‑Wort‑Untertitel (Sprecher + optional transkribierte Originalsprache via faster‑whisper)
* Soundeffekte (Whoosh, Hit, Riser vor #1) und Hintergrundmusik, Musik/Originalton werden unter dem Sprecher abgesenkt
* Lautheit auf −14 LUFS (Plattform‑Standard)

Musik: Standard ist selbst erzeugte Musik ohne Rechte Dritter. Eigene, lizenzierte Musik in `assets/music/` legen – sie erscheint dann in der Auswahl.

Hinweis 4K: Quellen sind meist 720p/1080p und werden hochskaliert – das ergibt scharfe Texte/Grafiken, aber keine zusätzlichen Details im Footage. 30‑fps‑Quellen werden auf 60 fps gebracht (Bilder verdoppelt; Zoom/Texte laufen mit echten 60 fps). Ein 4K60‑Render dauert je nach CPU einige Minuten.

## Ausgabe

`data/jobs/<id>/final.mp4`, `thumb.jpg`, `credits.txt` (inkl. Kurz‑Credit für die Beschreibung), `sources.json`.
