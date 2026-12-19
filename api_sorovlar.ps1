# Blokcheyn API siga ketma-ket so'rovlar yuboradi.
# Avval boshqa terminalda serverni ishga tushiring: python blockchain_api.py
$ErrorActionPreference = "Stop"
$base = "http://127.0.0.1:5000/api"

Write-Host "`n[1] GET /api/health" -ForegroundColor Cyan
Invoke-RestMethod -Method Get -Uri "$base/health" | ConvertTo-Json

Write-Host "`n[2] GET /api/chain (boshlang'ich holat)" -ForegroundColor Cyan
Invoke-RestMethod -Method Get -Uri "$base/chain" |
    Select-Object length, valid, validation_message | ConvertTo-Json

Write-Host "`n[3] POST /api/blocks (yangi blok)" -ForegroundColor Cyan
$body = '{"data":{"event":"Hujjat tasdiqlandi","document_id":"DOC-2026-02"}}'
Invoke-RestMethod -Method Post -Uri "$base/blocks" `
    -ContentType "application/json" -Body $body | ConvertTo-Json -Depth 5

Write-Host "`n[4] GET /api/chain/validate" -ForegroundColor Cyan
Invoke-RestMethod -Method Get -Uri "$base/chain/validate" | ConvertTo-Json

Write-Host "`n[5] POST /api/blocks (noto'g'ri so'rov)" -ForegroundColor Cyan
try {
    Invoke-RestMethod -Method Post -Uri "$base/blocks" `
        -ContentType "application/json" -Body '{"wrong":1}'
} catch {
    Write-Host "HTTP holat kodi:" ([int]$_.Exception.Response.StatusCode)
}
