from app.ocr import ocr_image
from app.agent import extract_ktp
# from app.bedrock_agent import extract_ktp

if __name__ == "__main__":
    text = ocr_image("sample/test2.jpeg")
    print("===== RAW OCR TEXT =====")
    print(text)
    print("===== END OCR TEXT =====")
    result = extract_ktp(text)
    print(result)
