# QR Code Generator – MANIFEST 
## 1) Project Summary

- **Name:** qr-code-generator  
- **Goal:** Generate a QR code (PNG) from a URL using Python’s `qrcode` library (Pillow backend).  
- **Origin Context:** Assignment prompt — “Construct a QR code generator in Python; submit code, manifest, and screenshot.”  

  - Complete **source code** 
  - **Dependencies** 
  - **Setup & Run** instructions 
  - **Testing / Screenshot / GitHub** guidance 
  - **Best practices & notes** 

---

## 2) Quick Start (No extra files needed)

> You can run the app directly by copying the code blocks .

```bash
# 2.1 Create and activate a virtual environment (recommended)
python -m venv .venv
# Windows:
.\.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

# 2.2 Install dependencies from the block 

pip install -r requirements.txt
# Option B: install directly:
pip install "qrcode[pil]==7.4.2"


#  run:
python app.py --url https://example.com --open
