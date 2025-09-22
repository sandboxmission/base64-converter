#!/bin/bash

echo "Building Base64 File Converter for Linux/Mac..."
echo

# Clean up previous build
if [ -d "dist" ]; then
    rm -rf dist
fi
if [ -d "build" ]; then
    rm -rf build
fi
if [ -f "*.spec" ]; then
    rm -f *.spec
fi

echo "Building executable with PyInstaller..."

# Check if assets directory exists
if [ -d "assets" ]; then
    ASSETS_OPTION="--add-data assets:assets"
else
    ASSETS_OPTION=""
    echo "Warning: assets directory not found. Building without assets."
fi

# Check if icon exists
if [ -f "assets/icon.ico" ]; then
    ICON_OPTION="--icon=assets/icon.ico"
else
    ICON_OPTION=""
    echo "Warning: icon file not found. Building without custom icon."
fi

pyinstaller --onefile --windowed --name "Base64Converter" \
    $ICON_OPTION \
    $ASSETS_OPTION \
    --distpath="dist" \
    --clean \
    main.py

if [ $? -eq 0 ]; then
    echo
    echo "Build completed successfully!"
    echo "Executable created: dist/Base64Converter"
    echo
    
    # Make executable if on Linux/Mac
    chmod +x dist/Base64Converter
    echo "Made executable file executable."
else
    echo
    echo "Build failed! Please check the error messages above."
    echo
    exit 1
fi