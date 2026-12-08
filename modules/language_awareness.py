from langdetect import detect
from deep_translator import GoogleTranslator

def detect_language(text):
    try:
        lang = detect(text)
        return lang
    except:
        return "en"

def translate_to_english(text, lang):
    if lang == "en":
        return text
    try:
        translated = GoogleTranslator(source=lang, target="en").translate(text)
        return translated
    except:
        return text
