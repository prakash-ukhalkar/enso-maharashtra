# Execute every notebook in order, saving outputs in place. Stops at the first failure.
param([string]$Python = "C:\venv310\Scripts\python.exe")
$nbDir = Join-Path $PSScriptRoot "notebooks"
foreach ($nb in Get-ChildItem $nbDir -Filter "*.ipynb" | Sort-Object Name) {
    Write-Host "==> $($nb.Name)  $(Get-Date -Format T)" -ForegroundColor Cyan
    & $Python -m nbconvert --to notebook --execute --inplace --ExecutePreprocessor.timeout=3600 $nb.FullName
    if ($LASTEXITCODE -ne 0) { Write-Host "FAILED: $($nb.Name)" -ForegroundColor Red; exit 1 }
}
Write-Host "Done. Report: reports\final_report.md" -ForegroundColor Green
