from PIL import Image
import pytesseract

def analyze_image_ocr(uploaded_file):
    try:
        img = Image.open(uploaded_file)
    except Exception as e:
        return {"error": str(e), "ocr_excerpt": ""}
    try:
        text = pytesseract.image_to_string(img)
    except Exception as e:
        text = ""
    return {"ocr_text": text, "ocr_excerpt": text[:400]}
