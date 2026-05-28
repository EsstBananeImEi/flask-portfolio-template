# DevIcon SVG Downloader und Kompressor

$iconsDir = "app/static/icons/skills"
$svgDir = "$iconsDir/svg"

# Verzeichnisse erstellen
New-Item -ItemType Directory -Force -Path $svgDir | Out-Null

Write-Host "Lade skills.json..." -ForegroundColor Cyan

# Skills aus JSON laden
$skillsJson = Get-Content "app/data/skills.json" -Raw | ConvertFrom-Json

# Extrahiere einzigartige Icon-Namen
$iconsList = @()
foreach ($skill in $skillsJson) {
    if ($skill.icon -match 'devicon-(\w+)-(\w+)') {
        $iconsList += @{
            name = $matches[1]
            variant = $matches[2]
        }
    }
}

# Entferne Duplikate
$icons = $iconsList | Group-Object -Property { "$($_.name)-$($_.variant)" } | ForEach-Object { $_.Group[0] }

Write-Host "Gefunden: $($icons.Count) einzigartige Icons" -ForegroundColor Green

$baseUrl = "https://cdn.jsdelivr.net/gh/devicons/devicon@latest/icons"
$downloaded = 0
$failed = 0

foreach ($icon in $icons) {
    $name = $icon.name
    $variant = $icon.variant
    
    # SVG URL konstruieren
    $svgUrl = "$baseUrl/$name/$name-$variant.svg"
    $outputPath = "$svgDir/$name-$variant.svg"
    
    try {
        Write-Host "  Lade $name-$variant.svg..." -NoNewline
        Invoke-WebRequest -Uri $svgUrl -OutFile $outputPath -ErrorAction Stop
        
        # SVG komprimieren (Whitespace entfernen)
        $svgContent = Get-Content $outputPath -Raw
        $svgContent = $svgContent -replace '\s+', ' '
        $svgContent = $svgContent -replace '>\s+<', '><'
        $svgContent = $svgContent.Trim()
        Set-Content -Path $outputPath -Value $svgContent -NoNewline
        
        Write-Host " OK" -ForegroundColor Green
        $downloaded++
    }
    catch {
        Write-Host " Fehler" -ForegroundColor Red
        $failed++
        
        # Versuche alternative Variante
        $altVariant = if ($variant -eq "original") { "plain" } else { "original" }
        $svgUrl = "$baseUrl/$name/$name-$altVariant.svg"
        
        try {
            Write-Host "  Versuche $name-$altVariant.svg..." -NoNewline
            Invoke-WebRequest -Uri $svgUrl -OutFile $outputPath -ErrorAction Stop
            
            # Komprimieren
            $svgContent = Get-Content $outputPath -Raw
            $svgContent = $svgContent -replace '\s+', ' '
            $svgContent = $svgContent -replace '>\s+<', '><'
            $svgContent = $svgContent.Trim()
            Set-Content -Path $outputPath -Value $svgContent -NoNewline
            
            # Datei umbenennen
            Rename-Item -Path $outputPath -NewName "$name-$variant.svg" -Force
            
            Write-Host " OK (Alternative)" -ForegroundColor Yellow
            $downloaded++
            $failed--
        }
        catch {
            Write-Host " Fehler" -ForegroundColor Red
        }
    }
}

Write-Host ""
Write-Host "Download abgeschlossen!" -ForegroundColor Green
Write-Host "Erfolgreich: $downloaded" -ForegroundColor Green
Write-Host "Fehlgeschlagen: $failed" -ForegroundColor Red
Write-Host "Pfad: $svgDir"
