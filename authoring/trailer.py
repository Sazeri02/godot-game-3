"""Edit a 30 fps recording of tests/trailer.gd on the beat.

See docs/DEVELOPMENT.md. Needs Python 3.10+ and FFmpeg with libx264.
The optional contact sheet command needs Pillow. The capture process writes
Motion JPEG / 48 kHz stereo AVI, with one PCM packet per video frame. Keep
the engine audio in sync across cuts and lay the score over the whole reel.
"""
from __future__ import annotations

import argparse
import io
import math
from pathlib import Path
import re
import shutil
import struct
import subprocess
import tempfile
import wave

ROOT = Path(__file__).resolve().parents[1]
SCORE = ROOT / "game/audio/music/switchback.ogg"
FPS = 30
BPM = 140
RATE = 48000
PACKET = RATE // FPS * 4
SHOTS = (
    "title,garage,board,pickup,cake,spill,bear,fish,magnet,tractor,mammoth,"
    "rain,bot,night,snow,rocket,house,piano,pumpkin,finish,launch,pilot"
)


class Take:
    """Index Godot's uncompressed audio and individual JPEGs without decoding."""

    def __init__(self, filename):
        self.source = Path(filename)
        log = self.source.with_suffix(".log").read_text()
        self.cuts = {k: int(n) for k, n in re.findall(r"^CUT (\w+) (\d+) ", log, re.M)}
        if not self.cuts:
            raise ValueError("No CUT markers. Keep the matching Godot .log next to the .avi.")
        if " @ 30 FPS" not in log:
            raise ValueError("The capture must run at 30 fps")
        self.frames = []
        with self.source.open("rb") as f:
            f.seek(f.read(4096).index(b"movi") + 4)
            end = self.source.stat().st_size
            while f.tell() + 8 <= end:
                k, size = struct.unpack("<4sI", f.read(8))
                if k not in (b"00db", b"00dc") or end < f.tell() + size + (size & 1) + 8 + PACKET:
                    break
                offset = f.tell()
                f.seek(size + (size & 1), 1)
                name, amount = struct.unpack("<4sI", f.read(8))
                if (name, amount) != (b"01wb", PACKET):
                    raise ValueError(f"Expected 48 kHz stereo, got {name!r}, {amount} bytes")
                self.frames.append((offset, size, f.tell()))
                f.seek(PACKET, 1)

    def pieces(self):
        names = list(self.cuts)
        for i, name in enumerate(names):
            if name == "end":
                continue
            start = self.cuts[name]
            last = self.cuts[names[i + 1]] if i + 1 < len(names) else len(self.frames)
            yield name, start, min(last, len(self.frames))

    def sheet(self, output, which, width, columns):
        from PIL import Image, ImageDraw
        h = round(width * 9 / 16)
        pieces = [(k, start, end) for k, start, end in self.pieces() if
                  (not which or k in which) and end > start]
        if not pieces:
            raise ValueError("No frames match")
        sheet = Image.new("RGB", ((width + 2) * columns, (h + 20) * len(pieces)), "#201826")
        draw = ImageDraw.Draw(sheet)
        with self.source.open("rb") as stream:
            for row, (k, start, end) in enumerate(pieces):
                for i in range(columns):
                    n = start + round((end - start - 1) * i / max(1, columns - 1))
                    offset, size, _ = self.frames[n]
                    stream.seek(offset)
                    im = Image.open(io.BytesIO(stream.read(size)))
                    im.draft("RGB", (width, h))
                    im.thumbnail((width, h))
                    x, y = i * (width + 2), row * (h + 20)
                    sheet.paste(im, (x, y))
                    draw.text((x, y + h + 2), f"{k} +{n - start}   #{n}", fill="#ffe0a2")
        sheet.save(output, quality=91)

    def cut(self, order, replace=None, only=()):
        missing = set(only).difference(replace.cuts if replace else ())
        unknown = set(only).difference(name for name, _, _ in order)
        if missing or unknown:
            raise ValueError(f"Cannot replace shots {sorted(missing | unknown)}")
        for take in (self, replace):
            if take and (not take.cuts.get("end") or len(take.frames) < take.cuts["end"]):
                raise ValueError(f"Movie still recording or incomplete: {take.source}")
        plan, beats, frame = [], 0, 0
        for name, shift, duration in order:
            beats += duration
            out = round(beats * 60 * FPS / BPM)
            count = out - frame
            use_alternate = replace and name in replace.cuts and (not only or name in only)
            take = replace if use_alternate else self
            start = take.cuts[name] + shift
            end = next(k for n, _, k in take.pieces() if n == name)
            if name == "spill":
                end = next(k for n, _, k in take.pieces() if n == "crash")
            if shift < 0 or start + count > end:
                raise ValueError(f"Missing footage for {name} at {start}+{count} (ends at {end})")
            plan.append((start, count, take))
            print(f"{frame / FPS:6.2f}  {name:<10} {take.source.stem} {start} + {count}")
            frame = out
        return plan


# (marker name, frames after marker, held beats). Offset with respect to
# the markers rather than the length of a previous shot.
EDIT = [
    ("title", 10, 4), ("garage", 5, 3), ("garage", 76, 5), ("board", 2, 4),
    ("board", 66, 4), ("pickup", 11, 6), ("cake", 21, 8), ("spill", 3, 6),
    ("bear", 12, 6), ("fish", 12, 6), ("magnet", 9, 6), ("tractor", 10, 4),
    ("mammoth", 13, 4), ("rain", 11, 4), ("bot", 10, 4), ("night", 9, 4),
    ("snow", 12, 4), ("house", 15, 4), ("piano", 10, 3), ("pumpkin", 17, 3),
    ("rocket", 17, 4), ("finish", 6, 6), ("finish", 140, 6),
    ("launch", 42, 6), ("launch", 194, 6), ("pilot", 41, 4), ("title", 21, 4),
]


def export(take, order, output, music=SCORE, replace=None, only=()):
    """Assemble the frames, treating cuts as intervals [a, b)."""
    import array
    import sys

    plan = take.cut(order, replace, only)
    frames = sum(c for _, c, _ in plan)
    duration = frames / FPS
    if duration > 192 * 60 / BPM:
        raise ValueError("Reel is longer than the score")
    print(f"{frames} frames in {duration:.3f} seconds")
    with tempfile.TemporaryDirectory() as temp:
        raw = Path(temp) / "edit.mjpeg"
        effects = Path(temp) / "effects.wav"
        with raw.open("wb") as out, wave.open(str(effects), "wb") as wav:
            wav.setparams((2, 2, RATE, 0, "NONE", "NONE"))
            for start, count, source in plan:
                audio = array.array("h")
                with source.source.open("rb") as stream:
                    for n in range(start, start + count):
                        offset, size, audio_offset = source.frames[n]
                        stream.seek(offset)
                        out.write(stream.read(size))
                        stream.seek(audio_offset)
                        audio.frombytes(stream.read(PACKET))
                if sys.byteorder != "little":
                    audio.byteswap()
                # Smooth the engine bed either side of an edit without
                # shifting transients relative to the picture.
                fade = round(.058 * RATE)
                for i in range(fade):
                    ramp = math.sin(i / fade * math.pi * .5)
                    for j in (i * 2, i * 2 + 1, -i * 2 - 1, -i * 2 - 2):
                        audio[j] = int(audio[j] * ramp)
                if sys.byteorder != "little":
                    audio.byteswap()
                wav.writeframesraw(audio.tobytes())

        filters = (
            f"[0:v]scale=in_range=full:out_range=limited:in_color_matrix=bt601:"
            f"out_color_matrix=bt709,format=yuv420p,setsar=1,"
            f"fade=t=in:s=0:n=5,fade=t=out:s={frames-14}:n=13[v];"
            f"[1:a]volume=-1.4dB[fx];[2:a]aresample=48000,atrim=duration={duration:.6f},"
            f"afade=t=in:st=0:d=0.02,afade=t=out:st={duration-1.66:.6f}:d=1.6,"
            f"volume=-4.8dB[m];[fx][m]amix=inputs=2:duration=first:normalize=0,"
            f"alimiter=limit=0.86:level=0:attack=5:release=100:latency=1[a]"
        )
        subprocess.run([
            "ffmpeg", "-hide_banner", "-loglevel", "error", "-y",
            "-framerate", str(FPS), "-f", "mjpeg", "-i", raw,
            "-i", effects, "-i", music, "-filter_complex_threads", "2",
            "-filter_complex", filters, "-map", "[v]", "-map", "[a]",
            "-colorspace", "bt709", "-color_trc", "bt709", "-color_primaries", "bt709",
            "-c:v", "libx264", "-threads", "3", "-preset", "slow", "-crf", "17",
            "-c:a", "aac", "-b:a", "224k", "-ar", str(RATE), "-movflags", "+faststart",
            "-metadata", "title=Don't Drop It!  •  In-game footage", output,
        ], check=True)


def record(take, engine, shots):
    """Use a temporary project for the capture-only display override."""
    take = take.resolve()
    if take.suffix.lower() != ".avi":
        raise ValueError("Capture needs an .avi path")
    log = take.with_suffix(".log")
    if take.exists() or log.exists():
        raise FileExistsError("Choose an unused capture name")
    game = ROOT / "game"
    if not (game / ".godot/imported").is_dir():
        raise FileNotFoundError("Open game/project.godot or run --import first")
    take.parent.mkdir(exist_ok=True, parents=True)
    with tempfile.TemporaryDirectory() as temp:
        project = Path(temp)
        for path in game.iterdir():
            if path.is_dir():
                (project / path.name).symlink_to(path, target_is_directory=True)
            elif path.name != "override.cfg":
                shutil.copy2(path, project / path.name)
        (project / "override.cfg").write_text(
            "[display]\nwindow/size/viewport_width=1280\nwindow/size/viewport_height=720\n"
            "[editor]\nmovie_writer/video_quality=0.94\n"
        )
        with log.open("w") as stdout:
            subprocess.run([
                engine, "--write-movie", take, "--fixed-fps", str(FPS), "--disable-vsync",
                "--rendering-method", "gl_compatibility", "--resolution", "1280x720",
                "--path", project, "-s", "res://tests/trailer.gd", "--", "--qa", shots
            ], stdout=stdout, stderr=subprocess.STDOUT, check=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_subparsers(dest="command", required=True)
    capture = modes.add_parser("capture")
    capture.add_argument("take", type=Path)
    capture.add_argument("--godot", default="godot4.8")
    capture.add_argument("--shots", default=SHOTS)
    sheet = modes.add_parser("sheet")
    sheet.add_argument("take", type=Path)
    sheet.add_argument("output", type=Path)
    sheet.add_argument("names", nargs="*")
    sheet.add_argument("--columns", type=int, default=5)
    sheet.add_argument("--width", type=int, default=264)
    movie = modes.add_parser("edit")
    movie.add_argument("take", type=Path)
    movie.add_argument("output", type=Path)
    movie.add_argument("--replace", type=Path, help="Alternate take with one or more repeated shots")
    movie.add_argument("--only", nargs="+", default=[],
                       help="Only use the named shots from the alternate take")
    args = parser.parse_args()
    if args.command == "capture":
        record(args.take, args.godot, args.shots)
    elif args.command == "sheet":
        Take(args.take).sheet(args.output, args.names, args.width, args.columns)
    else:
        export(Take(args.take), EDIT, args.output,
               replace=Take(args.replace) if args.replace else None, only=args.only)


if __name__ == "__main__":
    main()
