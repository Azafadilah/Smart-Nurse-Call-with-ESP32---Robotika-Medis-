@echo off
setlocal EnableExtensions DisableDelayedExpansion
pushd "%~dp0" || exit /b 1
title Smart Nurse Call - ROS 2 Jazzy
set "MODE=simulasi"
if /i "%~1"=="uji" set "MODE=uji"
if /i "%~1"=="esp32" set "MODE=esp32"
echo Smart Nurse Call - ROS 2 Jazzy / %MODE%
if not exist "pixi.lock" goto :extract
if not exist "pixi.toml" goto :extract
if not exist "jalankan.py" goto :extract
if not exist "ros2_ws\src\nurse_call\nurse_call\sensor.py" goto :extract
if /i not "%PROCESSOR_ARCHITECTURE%"=="AMD64" if /i not "%PROCESSOR_ARCHITEW6432%"=="AMD64" (
    echo Paket ini untuk Windows x64 pada prosesor Intel atau AMD.
    goto :failed
)
set "PYTHONHOME="
set "PYTHONPATH="
set "PYTHONNOUSERSITE=1"
set "AMENT_PREFIX_PATH="
set "AMENT_PYTHON_EXECUTABLE="
set "COLCON_PREFIX_PATH="
set "ROS_DISTRO="
set "PIXI=.tools\pixi-0.87.0.exe"
echo [1/2] Memeriksa Pixi. Unduhan pertama perlu internet.
powershell.exe -NoLogo -NoProfile -NonInteractive -Command ^
 "$ErrorActionPreference='Stop'; $ProgressPreference='SilentlyContinue';" ^
 "$file=$env:PIXI; $expected='b0d7245399db59479916cf5a0e888e9488a010aaa7dd0eef098021ae89a1b42e';" ^
 "if (!(Test-Path -LiteralPath $file) -or (Get-FileHash -LiteralPath $file -Algorithm SHA256).Hash -ne $expected) {" ^
 "  [Net.ServicePointManager]::SecurityProtocol=[Net.SecurityProtocolType]::Tls12;" ^
 "  New-Item -ItemType Directory -Force -Path '.tools' | Out-Null;" ^
 "  $tmp=$file+'.part'; Write-Host 'Mengunduh Pixi dari GitHub...';" ^
 "  Invoke-WebRequest -UseBasicParsing -Uri 'https://github.com/prefix-dev/pixi/releases/download/v0.87.0/pixi-x86_64-pc-windows-msvc.exe' -OutFile $tmp;" ^
 "  if ((Get-FileHash -LiteralPath $tmp -Algorithm SHA256).Hash -ne $expected) { throw 'SHA-256 Pixi salah. Unduhan dibatalkan.' };" ^
 "  Move-Item -LiteralPath $tmp -Destination $file -Force }"
if errorlevel 1 goto :failed
echo [2/2] Menyiapkan Python dan ROS 2 lalu menjalankan %MODE%.
echo Pemasangan awal mungkin memerlukan beberapa menit.
"%PIXI%" run --locked --manifest-path pixi.toml python jalankan.py %MODE%
if errorlevel 1 goto :failed
if /i "%MODE%"=="uji" pause
popd
exit /b 0

:extract
echo File proyek tidak lengkap. Ekstrak seluruh ZIP sebelum menjalankan MULAI.bat.
:failed
echo.
echo Periksa galat di atas dan panduan README.md. Tekan tombol untuk keluar.
pause >nul
popd
exit /b 1
