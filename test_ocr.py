import pyautogui
import pytesseract

pytesseract.pytesseract.tesseract_cmd = (
    r"C:\Program Files\Tesseract-OCR\tesseract.exe"
)

print("Take a screenshot and reading screen...")

image = pyautogui.screenshot()

text = pytesseract.image_to_string(image)

print("\n--- OCR RESULT ---")
print(text)
print("--- END ---")