import cv2
import tempfile
import os
from paddleocr import PaddleOCR
from app.ocr_base import OCRBase

class PaddleOCREngine(OCRBase):
    def __init__(self):
        self.ocr = PaddleOCR(
            use_angle_cls=True,
            lang="en"
        )

    def _preprocess(self, image_path: str) -> str:
        img = cv2.imread(image_path)
        if img is None:
            return image_path

        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

        # Increase contrast (CLAHE)
        clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))
        enhanced = clahe.apply(gray)

        # Light denoise
        enhanced = cv2.GaussianBlur(enhanced, (3, 3), 0)

        tmp = tempfile.NamedTemporaryFile(suffix=".png", delete=False)
        cv2.imwrite(tmp.name, enhanced)

        return tmp.name

    def read(self, image_path: str) -> dict:
        results = self.ocr.ocr(image_path)

        if not results or not isinstance(results, list):
            return {"text": "", "confidence": 0.0}

        result = results[0]  # PaddleOCR v3 returns a dict per image

        texts = result.get("rec_texts", [])
        scores = result.get("rec_scores", [])

        lines = []
        valid_scores = []
        for text, score in zip(texts, scores):
            if score >= 0.5 and isinstance(text, str) and len(text.strip()) > 1:
                lines.append(text.strip())
                valid_scores.append(score)

        avg_confidence = sum(valid_scores) / len(valid_scores) if valid_scores else 0.0
        
        return {
            "text": "\n".join(lines),
            "confidence": avg_confidence
        }


