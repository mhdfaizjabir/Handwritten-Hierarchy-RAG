# Start backend and frontend together
Write-Host "`n Starting Handwritten-Hierarchy-RAG`n" -ForegroundColor Cyan

# Backend
Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd '$PSScriptRoot\src'; python api.py" -WindowStyle Normal

Start-Sleep -Seconds 2

# Frontend dev server
Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd '$PSScriptRoot\frontend'; npm run dev" -WindowStyle Normal

Write-Host " Backend  -> http://localhost:8000" -ForegroundColor Green
Write-Host " Frontend -> http://localhost:5173" -ForegroundColor Green
Write-Host "`n Opening browser in 3 seconds...`n" -ForegroundColor Yellow
Start-Sleep -Seconds 3
Start-Process "http://localhost:5173"
