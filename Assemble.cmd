@echo off
setlocal
cd /d "%~dp0"
if not exist "Data\game.000" goto missing
if not exist "Data\program.000" goto missing
if exist "DontDropIt.exe" goto existing
if exist "DontDropIt.pck" goto existing
echo Assembling DontDropIt.exe...
copy /b /y Data\program.000+Data\program.001+Data\program.002+Data\program.003+Data\program.004+Data\program.005+Data\program.006+Data\program.007+Data\program.008+Data\program.009+Data\program.010+Data\program.011 "DontDropIt.exe.partial" >nul
if errorlevel 1 goto failed
if not exist "DontDropIt.exe.partial" goto failed
for %%F in ("DontDropIt.exe.partial") do if not "%%~zF"=="104472064" goto failed
echo Assembling DontDropIt.pck...
copy /b /y Data\game.000+Data\game.001+Data\game.002+Data\game.003+Data\game.004+Data\game.005+Data\game.006+Data\game.007+Data\game.008+Data\game.009+Data\game.010+Data\game.011+Data\game.012+Data\game.013+Data\game.014+Data\game.015+Data\game.016+Data\game.017+Data\game.018+Data\game.019+Data\game.020+Data\game.021+Data\game.022+Data\game.023+Data\game.024+Data\game.025+Data\game.026+Data\game.027+Data\game.028+Data\game.029+Data\game.030+Data\game.031+Data\game.032+Data\game.033+Data\game.034+Data\game.035+Data\game.036+Data\game.037+Data\game.038+Data\game.039+Data\game.040+Data\game.041+Data\game.042+Data\game.043+Data\game.044+Data\game.045+Data\game.046+Data\game.047+Data\game.048+Data\game.049+Data\game.050+Data\game.051+Data\game.052+Data\game.053+Data\game.054+Data\game.055+Data\game.056+Data\game.057+Data\game.058+Data\game.059+Data\game.060+Data\game.061+Data\game.062+Data\game.063+Data\game.064+Data\game.065+Data\game.066+Data\game.067+Data\game.068+Data\game.069+Data\game.070+Data\game.071 "DontDropIt.pck.partial" >nul
if errorlevel 1 goto failed
if not exist "DontDropIt.pck.partial" goto failed
for %%F in ("DontDropIt.pck.partial") do if not "%%~zF"=="639668688" goto failed
ren "DontDropIt.exe.partial" "DontDropIt.exe"
if errorlevel 1 goto failed
ren "DontDropIt.pck.partial" "DontDropIt.pck"
if errorlevel 1 goto failed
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
