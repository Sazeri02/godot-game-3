"""Build optional standalone audio deliverables from the edited WAV masters."""

import csv
import json
from pathlib import Path
from subprocess import run
import sys
from zipfile import ZipFile, ZIP_DEFLATED
import soundfile as sf
import numpy as np

out = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("build")
out.mkdir(parents=True, exist_ok=True)
src = Path(".scratch/audio-mix")
names = json.loads(Path("authoring/audio/music.json").read_text())
score = out / "Dont-Drop-It-Score.wav"
index = out / "Cue-list.csv"
rate = 48000
with (
    ZipFile(
        out / "Dont-Drop-It-Audio.zip", "w", compression=ZIP_DEFLATED, compresslevel=2
    ) as archive,
    index.open("w", encoding="utf-8", newline="") as f,
):
    writer = csv.writer(f)
    writer.writerow(
        ["Group", "Key", "Title", "Play", "Hz", "Channels", "Seconds", "BPM"]
    )
    for path in sorted(Path("game/audio").glob("*/*.ogg")):
        folder = path.parent.name
        key = path.stem
        file = src / ("" if folder == "music" else folder) / f"{key}.wav"
        info = sf.info(file)
        assert info.samplerate == rate and info.subtype == "PCM_24"
        mode = (
            "Loop"
            if folder in ("music", "ambience", "motor", "road", "sustain")
            else "Once"
        )
        tempo, _, title, _ = names.get(key, ["", 0, key.replace("_", " ").title(), ""])
        writer.writerow(
            [
                folder,
                key,
                title,
                mode,
                rate,
                info.channels,
                round(info.duration, 5),
                tempo,
            ]
        )
        archive.write(file, f"WAV/{folder}/{key}.wav")
    f.flush()
    archive.write(index, index.name)
    for path in sorted(Path(".scratch/album").glob("*.mp3")):
        archive.write(path, f"Score/{path.name}")

# Preserve each complete phrase, adding a short lead-in and rest between tracks.
with sf.SoundFile(score, "w", rate, 2, subtype="PCM_24") as album:
    for i, key in enumerate(names):
        y, sr = sf.read(src / f"{key}.wav", dtype="float32")
        assert sr == rate
        if i:
            album.write(np.zeros((rate, 2), dtype="float32"))
        fade = int(rate * 0.062)
        y[:fade] *= np.linspace(0, 1, fade)[:, None] ** 0.5
        y[-rate:] *= np.cos(np.linspace(0, np.pi / 2, rate))[:, None] ** 2
        print(names[key][2], round(album.tell() / rate, 3))
        album.write(y)
run(
    [
        "ffmpeg",
        "-v",
        "error",
        "-y",
        "-i",
        str(score),
        "-c:a",
        "libmp3lame",
        "-q:a",
        "1",
        "-metadata",
        "title=Don’t Drop It! • Complete instrumental score",
        str(score.with_suffix(".mp3")),
    ],
    check=True,
)
index.unlink()
