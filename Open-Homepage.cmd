@echo off
setlocal
pushd "%~dp0" || exit /b 1
if not exist "index.html" goto missing
if not exist "img\." goto missing
powershell.exe -NoLogo -NoProfile -NonInteractive -Command "$ErrorActionPreference='Stop'; $names=@(Get-ChildItem -LiteralPath '.\img' -File | Where-Object { $_.Extension -match '^\.(jpg|jpeg|jfif|png|webp|gif|bmp|avif|apng)$' } | ForEach-Object { $_.Name }); $json=ConvertTo-Json -InputObject $names -Compress; Set-Content -LiteralPath '.\photos-local.js' -Encoding UTF8 -Value ('window.joyPhotoNames = ' + $json + ';')"
if errorlevel 1 goto failed
start "" "index.html"
popd
exit /b 0
:missing
echo Extract the ZIP first. Keep index.html and the img folder beside this launcher.
goto stop
:failed
echo Could not update the photo list. Open index.html and select img under Beyond Work.
:stop
pause
popd
exit /b 1
