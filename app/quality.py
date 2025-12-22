# quality.py
import cv2
import numpy as np

class ImageQualityResult:
    def __init__(self, ok: bool, reasons: list[str], metrics: dict):
        self.ok = ok
        self.reasons = reasons
        self.metrics = metrics

    def to_dict(self):
        return {
            "ok": self.ok,
            "reasons": self.reasons,
            "metrics": self.metrics,
        }


def image_is_acceptable(image_path: str) -> ImageQualityResult:
    img = cv2.imread(image_path)

    if img is None:
        return ImageQualityResult(False, ["image_not_found"], {})

    h, w = img.shape[:2]
    reasons = []
    metrics = {}

    # 1. Resolution check (KTP needs decent resolution)
    metrics["width"] = w
    metrics["height"] = h
    if w < 600 or h < 400:
        reasons.append("resolution_too_low")

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # 2. Blur check (Laplacian variance)
    blur_score = cv2.Laplacian(gray, cv2.CV_64F).var()
    metrics["blur_score"] = blur_score
    if blur_score < 100:
        reasons.append("image_blurry")

    # 3. Contrast check
    contrast = gray.std()
    metrics["contrast"] = contrast
    if contrast < 40:
        reasons.append("low_contrast")

    # 4. Brightness check
    brightness = gray.mean()
    metrics["brightness"] = brightness
    if brightness < 60 or brightness > 200:
        reasons.append("bad_lighting")

    ok = len(reasons) == 0
    return ImageQualityResult(ok, reasons, metrics)
