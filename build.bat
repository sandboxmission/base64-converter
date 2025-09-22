@echo off
echo Building Base64 File Converter for Windows...
echo.

REM Clean up previous build
if exist "dist" rmdir /s /q dist
if exist "build" rmdir /s /q build
if exist "*.spec" del /q *.spec

echo Building executable with PyInstaller...
pyinstaller --onefile --windowed --name "Base64Converter" ^
    --icon="assets/icon.ico" ^
    --add-data "assets;assets" ^
    --distpath="dist" ^
    --clean ^
    main.py

if %ERRORLEVEL% EQU 0 (
    echo.
    echo Build completed successfully!
    echo Executable created: dist\Base64Converter.exe
    echo.
    pause
) else (
    echo.
    echo Build failed! Please check the error messages above.
    echo.
    pause
)