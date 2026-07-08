# Online Proctoring System - Start with ngrok tunnels
# This script starts the frontend, backend, and creates public URLs

Write-Host "Starting Online Proctoring System with ngrok tunnels..." -ForegroundColor Green
Write-Host ""

# Start Backend (FastAPI)
Write-Host "Starting Backend on port 8000..." -ForegroundColor Cyan
Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd C:\Users\ADMIN\Downloads\Online-Proctoring-System-proj-main\backend; python main.py"

# Wait for backend to start
Start-Sleep -Seconds 3

# Start Frontend (Vite)
Write-Host "Starting Frontend on port 5173..." -ForegroundColor Cyan
Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd C:\Users\ADMIN\Downloads\Online-Proctoring-System-proj-main\frontend; npm run dev"

# Wait for frontend to start
Start-Sleep -Seconds 3

# Start ngrok tunnel for Backend
Write-Host "Creating ngrok tunnel for Backend (port 8000)..." -ForegroundColor Cyan
Start-Process powershell -ArgumentList "-NoExit", "-Command", "ngrok http 8000 --log=stdout"

# Start ngrok tunnel for Frontend
Write-Host "Creating ngrok tunnel for Frontend (port 5173)..." -ForegroundColor Cyan
Start-Process powershell -ArgumentList "-NoExit", "-Command", "ngrok http 5173 --log=stdout"

Write-Host ""
Write-Host "========================================" -ForegroundColor Yellow
Write-Host "All services started!" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Yellow
Write-Host ""
Write-Host "Check the ngrok windows for your public URLs:" -ForegroundColor White
Write-Host "  - Frontend URL: Look for 'Forwarding' in the ngrok window (port 5173)" -ForegroundColor Magenta
Write-Host "  - Backend URL: Look for 'Forwarding' in the ngrok window (port 8000)" -ForegroundColor Magenta
Write-Host ""
Write-Host "IMPORTANT: Update your frontend API calls to use the Backend ngrok URL!" -ForegroundColor Red
Write-Host ""
Write-Host "To stop all services, close all the terminal windows." -ForegroundColor Gray
Write-Host ""
