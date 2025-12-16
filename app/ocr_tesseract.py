import cv2
import pytesseract
import os
from app.ocr_base import OCRBase

pytesseract.pytesseract.tesseract_cmd = (
    r"C:\Program Files\Tesseract-OCR\tesseract.exe"
)
os.environ["TESSDATA_PREFIX"] = (
    r"C:\Program Files\Tesseract-OCR\tessdata"
)

class TesseractOCR(OCRBase):
    def read(self, image_path: str) -> str:
        img = cv2.imread(image_path)

        # 1. Resize (VERY important for Tesseract)
        img = cv2.resize(img, None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC)

        # 2. Grayscale
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

        # 3. Denoise
        gray = cv2.bilateralFilter(gray, 9, 75, 75)

        # 4. Adaptive threshold (this is the big one)
        thresh = cv2.adaptiveThreshold(
            gray,
            255,
            cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
            cv2.THRESH_BINARY,
            31,
            2
        )

        # 5. Tesseract config tuned for documents
        config = (
            "--oem 3 "
            "--psm 11 "
            "-c preserve_interword_spaces=1"
        )

        text = pytesseract.image_to_string(
            thresh,
            lang="ind+eng",
            config=config
        )

        return text.strip()

