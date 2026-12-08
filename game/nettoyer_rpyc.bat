@echo off
setlocal
title Kami's Desires - Nettoyage Ren'Py
set "KD_GAME_DIR=%~dp0"
echo.
echo Nettoyage des fichiers compiles Ren'Py dans :
echo "%KD_GAME_DIR%"
echo Fermez le jeu et Ren'Py avant le nettoyage.
echo.
powershell.exe -NoLogo -NoProfile -Command "$ErrorActionPreference='Stop'; $root=$env:KD_GAME_DIR; $deleted=0; $failed=0; try { $files=@(Get-ChildItem -LiteralPath $root -Recurse -Force -File -Filter '*.rpyc' | Where-Object { $_.Extension -ieq '.rpyc' }); foreach ($file in $files) { try { Remove-Item -LiteralPath $file.FullName -Force -ErrorAction Stop; $deleted++ } catch { $failed++; Write-Warning ('Echec : ' + $file.FullName + ' : ' + $_.Exception.Message) } }; Write-Host ('Fichiers supprimes : ' + $deleted); Write-Host ('Echecs : ' + $failed); if ($failed -gt 0) { exit 1 }; exit 0 } catch { Write-Warning $_.Exception.Message; exit 1 }"
set "KD_EXIT=%ERRORLEVEL%"
echo.
if "%KD_EXIT%"=="0" (
    echo Nettoyage termine. Relancez le jeu pour recompiler les scripts.
) else (
    echo Nettoyage incomplet. Fermez Ren'Py et verifiez les permissions.
)
echo Les sources .rpy, les ressources et les sauvegardes ne sont pas supprimees.
pause
exit /b %KD_EXIT%
