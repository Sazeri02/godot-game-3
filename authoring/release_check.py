"""Smoke-test a Linux export with ordinary X11 input and a disposable save.

Install python-xlib and Pillow. Run inside a private display, for example
xvfb-run -a -s "-screen 0 1280x800x24" python authoring/release_check.py
No game test mode or test scripts are required in the export.
"""

import argparse
import os
from pathlib import Path
import subprocess
import tempfile
import time

from PIL import Image
from Xlib import X, XK, display, protocol
from Xlib.ext import xtest


def count_color(image, box, target, tolerance=6):
    """Allow for small renderer rounding differences in the HUD."""
    return sum(n for n, rgb in image.crop(box).getcolors(65536)
               if all(abs(i - j) <= tolerance for i, j in zip(rgb, target)))


def title(frame):
    return count_color(frame, (100, 314, 370, 413), (255, 200, 60)) > 3500


def garage(frame):
    return count_color(frame, (875, 461, 956, 540), (255, 200, 60)) > 310


def driver(frame):
    return count_color(frame, (0, 0, 150, 70), (39, 131, 109)) > 230


def paused(frame):
    return (count_color(frame, (438, 161, 530, 257), (255, 200, 60)) > 1800
            and count_color(frame, (421, 167, 544, 365), (255, 247, 222)) > 9700)


def run(executable, output):
    d = display.Display()
    root = d.screen().root
    # Xvfb has no WM to register the usual atoms before Godot looks them up.
    atoms = {k: d.intern_atom(k) for k in (
        "WM_PROTOCOLS", "WM_DELETE_WINDOW", "WM_TAKE_FOCUS", "_NET_WM_PING")}
    d.sync()
    start = time.monotonic()
    env = os.environ.copy()
    profile = Path(tempfile.mkdtemp(prefix="player-", dir=output))
    for key in ("XDG_DATA_HOME", "XDG_CONFIG_HOME", "XDG_CACHE_HOME"):
        env[key] = str(profile)
    command = [str(executable), "--audio-driver", "Dummy", "--resolution", "960x540"]
    log = output / "release.log"
    with log.open("wb") as fp:
        game = subprocess.Popen(command, cwd=executable.parent, env=env, stdout=fp, stderr=fp)

    def active():
        if game.poll() is not None:
            raise RuntimeError(f"Game exited early with {game.returncode}, see {log}")

    def key(name, on):
        code = d.keysym_to_keycode(XK.string_to_keysym(name))
        xtest.fake_input(d, X.KeyPress if on else X.KeyRelease, code)
        d.sync()

    def tap(name):
        key(name, True)
        time.sleep(.12)
        key(name, False)

    def capture():
        active()
        raw = window.get_image(0, 0, 960, 540, X.ZPixmap, 0xffffffff)
        return Image.frombytes("RGB", (960, 540), raw.data, "raw", "BGRX")

    def until(name, condition, limit=110):
        ends = time.monotonic() + limit
        while True:
            frame = capture()
            if condition(frame):
                print(f"{time.monotonic()-start:5.1f}s   {name}", flush=True)
                frame.save(output / f"{name}.png")
                return frame
            if time.monotonic() > ends:
                frame.save(output / f"missed-{name}.png")
                raise RuntimeError(f"Did not reach {name}. See {output}.")
            time.sleep(.24)

    try:
        window = None
        for _ in range(400):
            active()
            for item in root.query_tree().children:
                if item.get_attributes().map_state != X.IsViewable:
                    continue
                geometry = item.get_geometry()
                if (geometry.width, geometry.height) == (960, 540):
                    window = item
            if window is not None:
                break
            time.sleep(.1)
        if window is None:
            raise RuntimeError("Export did not open its window")
        window.set_input_focus(X.RevertToParent, X.CurrentTime)
        d.sync()
        until("title", title)
        tap("Return")
        until("garage", garage)
        tap("Return")
        idle = until("pickup", driver)
        key("w", True)
        # The numbered dial changes and the hints are replaced by steering instructions.
        dial = (830, 409, 960, 540)
        initial = idle.crop(dial).tobytes()

        def accelerating(frame):
            return (driver(frame) and
                    sum(abs(i - j) > 48 for i, j in
                        zip(frame.crop(dial).tobytes(), initial)) > 4200)

        until("road", accelerating, 65)
        key("w", False)
        tap("Escape")
        until("pause", paused)
        if atoms["WM_DELETE_WINDOW"] not in window.get_wm_protocols():
            raise RuntimeError("No close handler registered")
        event = protocol.event.ClientMessage(
            window=window, client_type=atoms["WM_PROTOCOLS"],
            data=(32, [atoms["WM_DELETE_WINDOW"], X.CurrentTime, 0, 0, 0]))
        window.send_event(event, event_mask=X.NoEventMask)
        d.sync()
        game.wait(timeout=45)
        if game.returncode != 0:
            raise RuntimeError(f"Exit code {game.returncode}. See {log}.")
        if not any(f.stat().st_size > 0 for f in profile.rglob("bluebell.cfg")):
            raise RuntimeError("Missing profile on shutdown")
        lines = log.read_text(errors="replace").splitlines()
        if any("ERROR:" in text or "FATAL" in text for text in lines):
            raise RuntimeError(f"Export logged an error. See {log}.")
        print("Window closed cleanly and profile was saved.", flush=True)
    finally:
        if game.poll() is None:
            game.terminate()
            game.wait(timeout=20)
        d.close()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("executable", type=Path, nargs="?",
                        default=Path("build/Linux/DontDropIt.x86_64"))
    parser.add_argument("--out", type=Path, default=Path("build/input-check"))
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    run(args.executable.resolve(), args.out.resolve())
