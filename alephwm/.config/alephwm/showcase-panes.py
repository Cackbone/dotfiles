#!/usr/bin/env python3
"""Panes of the showcase scene (scenes/showcase.toml): `clock` or `keys`, drawn centred
in the terminal they run in."""
import shutil
import signal
import sys
import time

MAGENTA, CYAN, ICE, FG, DIM = "e040fb", "00bcd4", "76e6f2", "e8e6ff", "8b8bc7"


def c(hexcol, s, bold=False):
    r, g, b = (int(hexcol[i:i + 2], 16) for i in (0, 2, 4))
    return f"\033[{'1;' if bold else ''}38;2;{r};{g};{b}m{s}\033[0m"


def run_pane(draw, every):
    """Redraw `draw(cols, rows)` centred, every `every` s and on resize; no cursor."""
    resized = [True]
    signal.signal(signal.SIGWINCH, lambda *_: resized.__setitem__(0, True))
    sys.stdout.write("\033[?25l")
    try:
        while True:
            cols, rows = shutil.get_terminal_size()
            lines = draw(cols, rows)
            out = "\033[H\033[2J" if resized[0] else "\033[H"
            resized[0] = False
            out += "\n" * max(0, (rows - len(lines)) // 2) + "\n".join(lines)
            sys.stdout.write(out)
            sys.stdout.flush()
            end = time.monotonic() + every
            while time.monotonic() < end and not resized[0]:
                time.sleep(0.05)
    except KeyboardInterrupt:
        pass
    finally:
        sys.stdout.write("\033[?25h")


def clock_pane():
    def draw(cols, rows):
        t = time.localtime()
        colon = ":" if t.tm_sec % 2 == 0 else " "
        s = time.strftime(f"%H{colon}%M{colon}%S", t)
        return [" " * max(0, (cols - len(s)) // 2) + c(MAGENTA, s, True)]
    run_pane(draw, 0.25)


KEYS = [
    ("Mod+Enter", "terminal"), ("Mod+D", "launcher"), ("Mod+E", "files"),
    ("Mod+F7", "now playing"), ("Mod+arrows", "focus · next screen"),
    ("Mod+R", "resize mode"), ("Mod+O", "overview"), ("Mod+A", "home · back"),
    ("Mod+& é \" ' (", "desktops 1-5"), ("Mod+Shift+Ctrl+←→", "window → screen"),
    ("Mod+V", "clipboard"), ("Mod+Alt+L", "lock"),
]


def keys_pane():
    def draw(cols, rows):
        kw = max(len(k) for k, _ in KEYS)
        width = kw + 3 + max(len(v) for _, v in KEYS)
        left = " " * max(0, (cols - width) // 2)
        lines = [left + c(CYAN, "AlephWM", True) + c(DIM, " · synthwave rice"), ""]
        for k, v in KEYS[: max(0, rows - 2)]:
            lines.append(left + c(ICE, k.ljust(kw), True) + c(DIM, " · ") + c(FG, v))
        return lines
    run_pane(draw, 5)


if __name__ == "__main__":
    {"clock": clock_pane, "keys": keys_pane}.get(sys.argv[1] if len(sys.argv) > 1 else "",
                                                 lambda: sys.exit(__doc__))()
