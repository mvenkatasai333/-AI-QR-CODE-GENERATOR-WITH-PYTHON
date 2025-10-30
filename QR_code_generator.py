#QR Code Generator 
from __future__ import annotations
import argparse
import os
import re
import sys
from urllib.parse import urlparse
import qrcode
from qrcode.constants import ERROR_CORRECT_M

def is_valid_url(url: str) -> bool:
    """Minimal URL validation (scheme + netloc)."""
    try:
        p = urlparse(url)
        return p.scheme in {"http", "https"} and bool(p.netloc)
    except Exception:
        return False
def safe_filename_from_url(url: str) -> str:
    """Create a safe default PNG filename based on the domain."""
    domain = urlparse(url).netloc or "qr"
    # replace anything not alnum, dot, dash with underscore
    base = re.sub(r"[^A-Za-z0-9._-]+", "_", domain)
    return f"{base}.png"

def generate_qr(url: str, out_path: str) -> str:
    """Generate a QR code PNG at out_path and return the path."""
    qr = qrcode.QRCode(
        version=None,                 # automatic fit
        error_correction=ERROR_CORRECT_M,  # 15% error correction
        box_size=10,                  # pixel size of each module
        border=4                      # quiet zone (recommended >= 4)
    )
    qr.add_data(url)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white")  # Pillow image
    img.save(out_path)
    return out_path
def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Generate a QR code PNG from a URL."
    )
    parser.add_argument(
        "--url",
        required=True,
        help="The URL to encode (e.g., https://bioxsystems.com/docs)."
    )
    parser.add_argument(
        "--out",
        default=None,
        help="Output PNG path (default: derived from URL domain, e.g., bioxsystems.com.png)."
    )
    parser.add_argument(
        "--open",
        action="store_true",
        help="Open the output image after saving (platform default viewer)."
    )
    args = parser.parse_args(argv)
    # Validate URL
    if not is_valid_url(args.url):
        print("Error: Please provide a valid URL starting with http:// or https://", file=sys.stderr)
        return 2
    # Decide output path
    out_path = args.out or safe_filename_from_url(args.url)
    # Ensure .png extension
    if not out_path.lower().endswith(".png"):
        out_path += ".png"
    # Generate
    try:
        saved = generate_qr(args.url, out_path)
        print(f"QR code saved to: {os.path.abspath(saved)}")
    except Exception as e:
        print(f"Failed to generate QR: {e}", file=sys.stderr)
        return 1
    # Optionally open in default viewer
    if args.open:
        try:
            if sys.platform.startswith("win"):
                os.startfile(saved)  # type: ignore[attr-defined]
            elif sys.platform == "darwin":
                os.system(f'open "{saved}"')
            else:
                os.system(f'xdg-open "{saved}"')
        except Exception:
            print("Note: Could not auto-open the image. You can open it manually.")
    return 0
if __name__ == "__main__":
    raise SystemExit(main())
