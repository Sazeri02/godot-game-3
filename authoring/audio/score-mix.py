from master import *
from pathlib import Path

game = Path("game/audio/music")
game.mkdir(parents=True, exist_ok=True)
album = Path(".scratch/album")
album.mkdir(exist_ok=True)
info = json.load(open("authoring/audio/music.json"))
for i, (key, (bpm, m, title, role)) in enumerate(info.items()):
    wav = dst / (key + ".wav")
    tag = [
        "-metadata",
        "artist=Don’t Drop It!",
        "-metadata",
        "title=" + title,
        "-metadata",
        "album=Don’t Drop It! • Instrumental score",
        "-metadata",
        f"track={i+1}",
    ]

    def encode(tgt, *opts):
        run(
            ["ffmpeg", "-v", "error", "-y", "-i", str(wav), *opts, *tag, str(tgt)],
            check=True,
        )

    ogg = game / (key + ".ogg")
    encode(ogg, "-c:a", "libvorbis", "-q:a", "5.4")
    encode(album / f"{i+1:02} {title}.mp3", "-c:a", "libmp3lame", "-q:a", "1")
    y, rate = sf.read(ogg)
    assert rate == sr and y.ndim == 2 and y.shape[1] == 2
    print(
        key,
        len(y) / sr,
        round(pyln.Meter(sr).integrated_loudness(y), 2),
        round(float(20 * np.log10(abs(y).max())), 2),
        flush=True,
    )
