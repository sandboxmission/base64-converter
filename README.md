# 🔄 Base64 File Converter

A user-friendly tool for converting files to Base64 with integrated Zlib compression.

Main Interface

![Main Interface](screenshots/main-interface.png)

Encoding Process

![Encoding Interface](screenshots/encode-process.png)


## ✨ Features

- **Simple GUI**: Intuitive user interface built with CustomTkinter
- **Compression**: Automatic Zlib compression for smaller Base64 files
- **MIME-Type Preservation**: Saves original format and filename
- **Bidirectional**: Encoding and decoding in one tool
- **Automatic File Naming**: No manual path inputs required

## 🚀 Quick Start

### Option 1: Ready-to-use EXE (Windows)
1. Download `Base64Converter.exe` from [Releases](../../releases)
2. Double-click and start using it!

### Option 2: Run with Python
```bash
# Clone repository
git clone https://github.com/sandboxmission/base64-file-converter.git
cd base64-file-converter

# Install dependencies
pip install -r requirements.txt

# Start app
python main.py
```

## 📖 Usage

### Convert File to Base64:
1. Select **"Encode"** tab
2. **"Select Input File"** → Choose your file
3. **"Convert"** → Done!

The converted file will be saved as `originalname_encoded.txt` in the same folder.

### Restore Base64 to File:
1. Select **"Decode"** tab
2. **"Select Base64 File"** → Choose your .txt file
3. **"Restore"** → Original file is restored!

The file will be saved as `restored_originalname.ext`.

## 🛠️ Build Your Own EXE

```bash
# Install dependencies
pip install -r requirements.txt

# Windows
build.bat

# Linux/Mac
chmod +x build.sh
./build.sh
```

Find the finished EXE in the `dist/` folder.

## 📁 Project Structure

```
base64-file-converter/
├── main.py              # Main application
├── requirements.txt     # Python dependencies
├── build.bat           # Windows build script
├── build.sh            # Linux/Mac build script
├── assets/
│   ├── logo.png        # App logo
│   └── icon.ico        # Window icon
├── dist/               # Built EXE (after build)
└── README.md           # This file
```

## 🎯 Why This Tool?

- **Compression**: Up to 90% smaller Base64 files through Zlib
- **Metadata**: MIME-Type and filename are preserved
- **User-friendly**: No command line required
- **Portable**: Single EXE file, no installation needed

## 🐛 Issues or Feature Requests?

Simply create an [Issue](../../issues) or [Pull Request](../../pulls)!

---

⭐ **Like this tool? Give it a star!**
