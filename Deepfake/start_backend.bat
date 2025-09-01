@echo off
echo Starting Deepfake Detection Backend...
echo.

cd backend

echo Installing dependencies...
py -m pip install -r requirements.txt

echo.
echo Starting server on http://localhost:8000
echo API documentation available at http://localhost:8000/docs
echo.

py -m uvicorn server:app --host 0.0.0.0 --port 8000 --reload

pause
