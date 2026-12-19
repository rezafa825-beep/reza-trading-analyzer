"""Local OCR metadata extraction; no market prediction."""
import re
from PIL import Image, ImageOps
import pytesseract

def recognize(path):
    with Image.open(path) as im:
        if im.width * im.height > 25_000_000:
            raise ValueError("Gambar terlalu besar (maksimal 25 megapixel).")
        w, h = im.size
        # MetaTrader screenshots: symbol/timeframe top left, price at right.
        header = im.crop((0, 0, int(w*.40), int(h*.18)))
        header = ImageOps.invert(ImageOps.grayscale(header)).resize((int(w*.40)*3, int(h*.18)*3))
        text = pytesseract.image_to_string(header, config="--psm 6")
        match = re.search(r'([A-Za-z0-9._]+)\s*,\s*(M1|M5|M15|M30|H1|H4|D1|W1|MN1)\b', text, re.I)
        price_crop = im.crop((int(w*.925), 0, w, h))
        price_crop = ImageOps.invert(ImageOps.grayscale(price_crop)).resize((max(1,int(w*.075)*3),h*3))
        price_text = pytesseract.image_to_string(price_crop, config="--psm 6")
        numbers = re.findall(r'\b\d{2,6}[.,]\d{2,5}\b', price_text)
        return {"symbol": match.group(1) if match else None,
                "timeframe": match.group(2).upper() if match else None,
                "price_candidates": numbers, "header_ocr": text.strip(),
                "price_ocr": price_text.strip(), "width": w, "height": h,
                "status": "needs_manual_verification"}
