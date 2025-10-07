Write-Host "Setting up environment variables for LLM-Powered Gmail Management..." -ForegroundColor Green
Write-Host ""

$env:GCP_PROJECT_ID="newproject-fa93d"
$env:GCP_REGION="us-central1"

Write-Host "Environment variables set:" -ForegroundColor Yellow
Write-Host "GCP_PROJECT_ID=$env:GCP_PROJECT_ID" -ForegroundColor Cyan
Write-Host "GCP_REGION=$env:GCP_REGION" -ForegroundColor Cyan
Write-Host ""

Write-Host "Now running the application..." -ForegroundColor Green
python run.py

Write-Host ""
Write-Host "Press any key to continue..." -ForegroundColor Gray
$null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")
