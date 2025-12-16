# app/ocr.py

# 🔁 SWITCH HERE
USE_PADDLE = False

if USE_PADDLE:
    from app.ocr_paddle import PaddleOCREngine
    _engine = PaddleOCREngine()
else:
    from app.ocr_tesseract import TesseractOCR
    _engine = TesseractOCR()

def ocr_image(path: str) -> str:
    return _engine.read(path)
