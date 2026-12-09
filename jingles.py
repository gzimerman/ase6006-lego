"""Shared jingle scores and (frequency in Hz, duration in ms) tone sequences."""

JINGLES = {
    "distance-on": ((1000, 100),),
    "distance-off": ((400, 100),),
    "proximity": ((800, 80),),
    "dark": ((330, 200),),
    "cyan": ((1000, 200),),
    "red": ((660, 200), (880, 200)),
    "green": ((880, 200),),
    "blue": ((440, 200),),
    "yellow": ((550, 200),),
    "unknown-color": ((200, 100),),
}


# The Time Is Now: two-bar brass hook.
_FANFARE = (
    "G4/8_ A4/16 F4/16 R/16 G4/8._ R/2 "
    "Bb4/8_ A4/16 F4/16 R/16 G4/8._ R/2"
).split()

# Native Pybricks note scores paired with tempo in beats per minute.
SCORES = {
    "menu": (_FANFARE * 3, 91),
}


def play_jingle(speaker, wait, name):
    """Play a named sequence on a Pybricks speaker."""
    if name in SCORES:
        notes, tempo = SCORES[name]
        previous_volume = speaker.volume()
        try:
            speaker.volume(100)
            speaker.play_notes(notes, tempo=tempo)
        finally:
            speaker.volume(previous_volume)
        return

    for frequency, duration in JINGLES[name]:
        if frequency:
            speaker.beep(frequency, duration)
        else:
            wait(duration)
