from app.quality import image_is_acceptable
from app.ocr import ocr_image
from app.agent import extract_ktp

IMAGE_PATH = "sample/testktp.jpg"

# Step 1: quality gate
quality = image_is_acceptable(IMAGE_PATH)

if not quality.ok:
    print("❌ Image rejected")
    print(quality.to_dict())
    exit(1)

# Step 2: OCR
ocr_result = ocr_image(IMAGE_PATH)
text = ocr_result["text"]
confidence = ocr_result["confidence"]

print(f"OCR Confidence: {confidence:.2f}")

if confidence < 0.90:  # 90% confidence threshold
    print("❌ Image rejected due to low OCR confidence")
    print(f"Confidence: {confidence}")
    exit(1)

print("===== RAW OCR TEXT =====")
print(text)
print("===== END OCR TEXT =====")

# Step 3: LLM extraction
result = extract_ktp(text)
print(result)
