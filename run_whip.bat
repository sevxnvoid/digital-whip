@echo off
echo Installing dependencies...
pip install -r requirements.txt
echo.
echo Starting Digital Whip...
python digital_whip.py
pause
