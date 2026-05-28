# Script zum Herunterladen von DevIcon lokal

$staticDir = "app/static"
$deviconDir = "$staticDir/devicon"
$cssFile = "$deviconDir/devicon.min.css"
$fontsDir = "$deviconDir/fonts"

# Verzeichnisse erstellen
New-Item -ItemType Directory -Force -Path $deviconDir | Out-Null
New-Item -ItemType Directory -Force -Path $fontsDir | Out-Null

Write-Host "Lade DevIcon CSS herunter..." -ForegroundColor Cyan

# CSS herunterladen
$cssUrl = "https://cdn.jsdelivr.net/gh/devicons/devicon@latest/devicon.min.css"
Invoke-WebRequest -Uri $cssUrl -OutFile $cssFile

Write-Host "CSS heruntergeladen: $cssFile" -ForegroundColor Green

# CSS-Datei lesen und Font-URLs extrahieren
$cssContent = Get-Content $cssFile -Raw

# Font-URLs finden (woff2, woff, ttf, eot, svg)
$fontUrls = [regex]::Matches($cssContent, 'url\("?fonts/([^)"]+)"?\)') | 
    ForEach-Object { $_.Groups[1].Value }

Write-Host "Lade $($fontUrls.Count) Font-Dateien herunter..." -ForegroundColor Cyan

foreach ($fontUrl in $fontUrls) {
    # Vollstaendige CDN-URL erstellen
    $fullUrl = "https://cdn.jsdelivr.net/gh/devicons/devicon@latest/fonts/$fontUrl"
    
    # Dateiname extrahieren (ohne Query-Parameter)
    $fileName = $fontUrl -replace '\?.*$', ''
    $outputPath = "$fontsDir/$fileName"
    
    try {
        Invoke-WebRequest -Uri $fullUrl -OutFile $outputPath
        Write-Host "  OK $fileName" -ForegroundColor Green
    } catch {
        Write-Host "  Fehler bei $fileName : $_" -ForegroundColor Red
    }
}

# CSS-Pfade anpassen (von ../fonts zu ./fonts)
$cssContent = $cssContent -replace '\.\.\/fonts\/', '.\/fonts\/'
Set-Content -Path $cssFile -Value $cssContent

Write-Host ""
Write-Host "DevIcon wurde erfolgreich lokal gespeichert!" -ForegroundColor Green
Write-Host "Pfad: $deviconDir" -ForegroundColor Yellow
