# Don't Drop It! for Windows

[Download the game ZIP](https://codeload.github.com/Sazeri02/godot-game-3/zip/refs/heads/windows-playtest) · [Watch gameplay](https://raw.githubusercontent.com/Sazeri02/godot-game-3/main/docs/play/Dont-Drop-It-Gameplay.mp4) · [Game source](https://github.com/Sazeri02/godot-game-3/tree/main)

1. In File Explorer, choose **Extract All**. Allow about 2 GB free. Open the extracted folder.
2. Double-click **Assemble.cmd** once. It joins the local pieces with Windows' built-in copy command. Wait for **Ready**.
3. Double-click **DontDropIt.exe** to play. Keep **DontDropIt.pck** next to it. On later launches go straight to the EXE.

This is an unsigned x86-64 playtest. Windows may warn about unsigned software. No installer, administrator access, extra software or internet connection is required to assemble or play. The game writes saves and pictures to your Godot user data folder.

Press Enter twice to start the first delivery. W accelerates, S brakes, A and D steer. Tap the space bar to steady the wedding cake. See [the controls](CONTROLS.txt) for more.

The pieces keep the build within GitHub's individual file size limit. The assembly script is plain text. [SHA256.txt](SHA256.txt) lists the two original checksums. Run the following in PowerShell in the extracted directory to compare them before starting the game.

```powershell
Get-FileHash -Algorithm SHA256 -Path .\DontDropIt.exe, .\DontDropIt.pck
```
