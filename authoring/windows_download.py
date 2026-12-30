"""Prepare a Windows playtest as a self-contained GitHub branch ZIP.

Pass the Windows ZIP produced by package.py and an empty directory. Every
piece has a fixed file name, length and order. The Windows copy command is
sufficient to put the original files back together. No downloads at startup.
The standalone release ZIP from package.py needs no joining step.
"""
from __future__ import annotations

import argparse
import hashlib
from pathlib import Path
import zipfile

PIECE = 9_000_000
FILES = {"DontDropIt.exe": "program", "DontDropIt.pck": "game"}


def windows_file(path, content):
    path.write_bytes((content.strip().replace("\r", "") + "\n").replace("\n", "\r\n").encode("ascii"))


def make(source: Path, destination: Path):
    if destination.exists() and any(destination.iterdir()):
        raise ValueError(f"Pick an empty directory. {destination} contains files.")
    pieces = destination / "Data"
    pieces.mkdir(parents=True, exist_ok=True)
    instructions = []
    checks = []
    sums = []
    with zipfile.ZipFile(source) as zf:
        welcome = zf.read("START HERE.txt").decode("utf-8")
        for file, stem in FILES.items():
            digest = hashlib.sha256()
            size = 0
            paths = []
            with zf.open(file) as f:
                while part := f.read(PIECE):
                    digest.update(part)
                    name = f"{stem}.{len(paths):03d}"
                    (pieces / name).write_bytes(part)
                    paths.append("Data\\" + name)
                    size += len(part)
            sums.append(f"{digest.hexdigest()}  {file}")
            checks.append(f'if exist "{file}" goto existing')
            instructions += [
                f'echo Assembling {file}...',
                f'copy /b /y {"+".join(paths)} "{file}.partial" >nul',
                'if errorlevel 1 goto failed',
                f'if not exist "{file}.partial" goto failed',
                f'for %%F in ("{file}.partial") do if not "%%~zF"=="{size}" goto failed',
            ]
    for file in FILES:
        instructions += [f'ren "{file}.partial" "{file}"', 'if errorlevel 1 goto failed']

    windows_file(destination / "Assemble.cmd", r"""
@echo off
setlocal
cd /d "%~dp0"
if not exist "Data\game.000" goto missing
if not exist "Data\program.000" goto missing
""" + "\n".join(checks + instructions) + r"""
echo Ready. Open DontDropIt.exe to play.
echo Keep DontDropIt.pck beside it.
pause
exit /b 0

:missing
echo Extract the entire GitHub ZIP first, including the Data folder.
pause
exit /b 1

:existing
echo The game files already exist here. Open DontDropIt.exe to play.
echo For a fresh build, extract the ZIP into a new folder.
pause
exit /b 1

:failed
echo The join did not finish. Check available space and extract the full
echo ZIP again into a new writable folder. Two GB of free space is enough.
pause
exit /b 1
""")
    windows_file(destination / "SHA256.txt", "\n".join(sums))
    windows_file(destination / "CONTROLS.txt", welcome.replace(
        "Extract the whole folder and double-click DontDropIt.exe.",
        "Extract the whole ZIP, run Assemble.cmd once and open DontDropIt.exe."))
    text = """# Don't Drop It! for Windows

[Download the game ZIP](https://codeload.github.com/Sazeri02/godot-game-3/zip/refs/heads/windows-playtest) · [Watch gameplay](https://raw.githubusercontent.com/Sazeri02/godot-game-3/main/docs/play/Dont-Drop-It-Gameplay.mp4) · [Game source](https://github.com/Sazeri02/godot-game-3/tree/main)

1. In File Explorer, choose **Extract All**. Allow about 2 GB free. Open the extracted folder.
2. Double-click **Assemble.cmd** once. It joins the local pieces with Windows' built-in copy command. Wait for **Ready**.
3. Double-click **DontDropIt.exe** to play. Keep **DontDropIt.pck** next to it. On later launches go straight to the EXE.

This is an unsigned x86-64 playtest. Windows may warn about unsigned software. No installer, administrator access, extra software or internet connection is required to assemble or play. The game writes saves and pictures to your Godot user data folder.

Press Enter twice to start the first delivery. W accelerates, S brakes, A and D steer. Tap the space bar to steady the wedding cake. See [the controls](CONTROLS.txt) for more.

The pieces keep the build within GitHub's individual file size limit. The assembly script is plain text. [SHA256.txt](SHA256.txt) lists the two original checksums. Run the following in PowerShell in the extracted directory to compare them before starting the game.

```powershell
Get-FileHash -Algorithm SHA256 -Path .\\DontDropIt.exe, .\\DontDropIt.pck
```
"""
    (destination / "README.md").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("windows_zip", type=Path)
    parser.add_argument("out", type=Path)
    options = parser.parse_args()
    make(options.windows_zip, options.out)
