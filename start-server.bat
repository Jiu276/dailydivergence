@echo off
cd /d "%~dp0"
echo.
echo  Daily Divergence - local preview
echo  Open in browser: http://127.0.0.1:5500/
echo.
echo  Press Ctrl+C to stop the server.
echo.
python -m http.server 5500 --bind 127.0.0.1
pause
