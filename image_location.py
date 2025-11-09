import requests
import pytesseract
from PIL import Image
import spacy

nlp = spacy.load("en_core_web_sm")

def extract_text(image_path):
    img = Image.open(image_path)
    text = pytesseract.image_to_string(img)
    return text.strip()

