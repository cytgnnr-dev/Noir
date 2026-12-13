"""THE PARADOX — Episode 1: "That's Gonna Be Extra". Shot list + dialogue (single source of truth)."""

TITLE = "That's Gonna Be Extra"


def L(c, k, x, y, s, flip=False, **kw):
    return dict(c=c, k=k, x=x, y=y, s=s, flip=flip, **kw)


# framing presets
def DEL(e):  return [L("del", e, 540, 1990, 1.12)]
def OTIS(e): return [L("otis", e, 540, 2010, 1.02)]
WIDE = [L("del", "34", 790, 2160, 0.84, flip=True), L("otis", "34", 250, 2075, 0.80, front=True)]

# shot: bg, layers, line=(speaker, text) | None, hold (extra seconds), cam=(z0, z1), fx, dur (fixed)
SHOTS = [
    # --- cold open
    dict(bg="sky", dur=6.5, cam=(1.18, 1.0), fx=["watcher_blink@3.2", "caption:GRAVEL BEND — 3:12 A.M."]),
    dict(bg="title", dur=3.5),
    dict(bg="gas_ext", dur=5.0, fg="gas_ext_fg", cam=(1.0, 1.06),
         layers=[L("otis", "side", -150, 1650, 0.27, run=(-150, 800, 0.4, 3.6))], fx=["sign_flicker", "chime@3.9"]),
    # --- inside
    dict(bg="interior", fg="counter_fg", layers=WIDE, line=("otis", "Del. Del. DEL."), cam=(1.0, 1.04)),
    dict(bg="interior_blur", fg="counter_mcu", layers=DEL("neutral"), line=("del", "Welcome to Gas-N-Go-Away. Please go away.")),
    dict(bg="reverse_blur", layers=OTIS("terrified"), line=("otis", "The eye blinked."), cam=(1.0, 1.08)),
    dict(bg="interior_blur", fg="counter_mcu", layers=DEL("neutral"), line=("del", "Okay."), hold=0.6),
    dict(bg="reverse_blur", layers=OTIS("annoyed"), line=("otis", "The giant eye. In the sky. It blinked. It has never blinked. Not once in my entire life.")),
    dict(bg="interior_blur", fg="counter_mcu", layers=DEL("neutral"), line=("del", "Maybe it had something in it.")),
    dict(bg="reverse_blur", layers=OTIS("terrified"), line=("otis", "What would get in THAT eye? What is big enough to—"), cam=(1.0, 1.1)),
    dict(bg="interior_blur", fg="counter_mcu", layers=DEL("smug"), line=("del", "You want a slushie or not?")),
    dict(bg="interior", fg="counter_fg", layers=WIDE, line=("otis", "Okay. Okay okay okay. No. Listen."), cam=(1.0, 1.05)),
    dict(bg="reverse_blur", layers=OTIS("neutral"), line=("otis", "Every time something weird happens, the town resets. Little stuff changes. Street names. Somebody's dog.")),
    dict(bg="interior_blur", fg="counter_mcu", layers=DEL("neutral"), line=("del", "Uh-huh.")),
    dict(bg="reverse_blur", layers=OTIS("neutral"), line=("otis", "And nobody remembers. Except me."), cam=(1.0, 1.06)),
    dict(bg="interior_blur", fg="counter_mcu", layers=DEL("annoyed"), line=("del", "That sounds exhausting.")),
    dict(bg="reverse_blur", layers=OTIS("annoyed"), line=("otis", "It IS exhausting! So I need you to tell me what's different.")),
    dict(bg="interior_blur", fg="counter_mcu", layers=DEL("neutral"), line=("del", "Different from what?")),
    dict(bg="reverse_blur", layers=OTIS("terrified"), line=("otis", "From before the blink!"), fx=["shake"]),
    dict(bg="interior", fg="counter_fg", layers=WIDE, line=("del", "...The slushie machine is blue."), hold=0.8, cam=(1.0, 1.08)),
    dict(bg="reverse_blur", layers=OTIS("neutral"), line=("otis", "It's always been blue.")),
    dict(bg="interior_blur", fg="counter_mcu", layers=DEL("neutral"), line=("del", "It was red, Otis."), hold=0.5),
    dict(bg="slush_blue", dur=1.4, cam=(1.0, 1.15)),
    dict(bg="slush_red", dur=0.5, fx=["glitch"]),
    dict(bg="reverse_blur", layers=OTIS("terrified"), line=("otis", "...You remember?"), cam=(1.0, 1.25), hold=0.4),
    dict(bg="interior_blur", fg="counter_mcu", layers=DEL("neutral"), line=("del", "I remember everything. I just don't make it my whole personality.")),
    dict(bg="reverse_blur", layers=OTIS("terrified"), line=("otis", "SINCE WHEN?!"), fx=["shake"]),
    dict(bg="interior_blur", fg="counter_mcu", layers=DEL("neutral"), line=("del", "Since I was twelve. First reset. Lost a sister. Gained a hamster.")),
    dict(bg="interior_blur", fg="counter_mcu", layers=DEL("smug"), line=("del", "Honestly? Upgrade."), cam=(1.05, 1.12)),
    dict(bg="reverse_blur", layers=OTIS("annoyed"), line=("otis", "Why didn't you TELL me?")),
    dict(bg="interior_blur", fg="counter_mcu", layers=DEL("neutral"), line=("del", "You never asked. You just talk.")),
    dict(bg="reverse_blur", layers=OTIS("annoyed"), dur=1.8, cam=(1.0, 1.04)),
    dict(bg="interior", fg="counter_jar", layers=WIDE, line=("del", "Anyway. Since you're here—"), fx=["jar_rise"]),
    dict(bg="jar_insert", line=("del", "One Tuesday. Original timeline. Slightly used."), cam=(1.0, 1.1), offscreen=True),
    dict(bg="reverse_blur", layers=OTIS("neutral"), line=("otis", "You... sell old Tuesdays?")),
    dict(bg="interior_blur", fg="counter_mcu", layers=DEL("smug"), line=("del", "Mostly Tuesdays. People love a Tuesday.")),
    dict(bg="reverse_blur", layers=OTIS("neutral"), line=("otis", "...How much?"), hold=0.3),
    dict(bg="interior_blur", fg="counter_mcu", layers=DEL("neutral"), line=("del", "For you? Twelve bucks.")),
    dict(bg="jar_insert", dur=1.6, fx=["flash@0.6", "glitch@0.6"], cam=(1.1, 1.3)),
    dict(bg="reverse_blur", layers=OTIS("laugh"), line=("otis", "Wait. In this Tuesday... I had a girlfriend?"), cam=(1.0, 1.06)),
    dict(bg="interior_blur", fg="counter_mcu", layers=DEL("neutral"), line=("del", "You did.")),
    dict(bg="reverse_blur", layers=OTIS("terrified"), line=("otis", "WHO?!"), fx=["shake"]),
    dict(bg="interior_blur", fg="counter_mcu", layers=DEL("smug"), line=("del", "That's gonna be extra."), cam=(1.0, 1.18), hold=0.8),
    # --- button
    dict(bg="sky", dur=2.6, fx=["watcher_blink@0.6", "glitch@1.3"], cam=(1.25, 1.25)),
    dict(bg="slush_green", dur=1.6, cam=(1.0, 1.08)),
    dict(bg="reverse_blur", layers=OTIS("terrified"), line=("otis", "...No."), hold=0.8, cam=(1.0, 1.15)),
    dict(bg="interior_blur", fg="counter_mcu", layers=DEL("smug"), line=("del", "That one's free."), hold=0.6),
    dict(bg="endcard", dur=4.0),
]
