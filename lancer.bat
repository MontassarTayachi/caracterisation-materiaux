@echo off
chcp 65001 >nul
cd /d "%~dp0"
echo Site de revision : http://127.0.0.1:8000/
echo Laissez cette fenetre ouverte pendant la revision. Fermez-la pour arreter le site.
start "" http://127.0.0.1:8000/
python -m http.server 8000 --bind 127.0.0.1
pause
