"""Felles mal for merker og fart. Velg et sammenhengende måleintervall."""
import numpy as np


def jevnt(x, y, h):
    if h <= 0 or len(x) < 3 or np.any(np.diff(x) <= 0):
        raise ValueError("Sjekk steglengde, rekkefølge og doble punkter.")
    if np.max(np.diff(x)) > 2*h:
        raise ValueError("Stort hull i serien. Velg en ny serie eller et annet gitter.")
    gitter = x[0] + h*np.arange(1 + int(np.floor((x[-1]-x[0])/h + 1e-9)))
    if len(gitter) < 3:
        raise ValueError("For kort serie.")
    return gitter, np.interp(gitter, x, y)


def glatt(signal, r, steg):
    if not 0 <= r <= 0.5 or steg < 0:
        raise ValueError("Bruk 0 ≤ r ≤ 0,5 og et ikke-negativt antall steg.")
    u = np.array(signal, dtype=float)
    for k in range(steg):
        ny = u.copy()  # Endene beholder startverdiene.
        for i in range(1, len(u)-1):
            V, M, H = u[i-1], u[i], u[i+1]
            ny[i] = M + r*(V - 2*M + H)
        u = ny
    return u


def sammenlign(signal, r, steg, enhet):
    """Sammenlign ved samme diffusjonstid på samme gitter."""
    if steg > 0:
        vanlig = glatt(signal, r, steg)
        finere = glatt(signal, r/2, 2*steg)
        forskjell = np.max(abs(vanlig - finere))
        print("Største forskjell med halvert tidssteg", round(forskjell, 4), enhet)
