from PIL import Image, ImageEnhance, ImageFilter
import pytesseract


pytesseract.pytesseract.tesseract_cmd = (
    r"C:\\Program Files\\Tesseract-OCR\\tesseract.exe"
)


def extract_text_from_image(image_file):

    # Open image
    image = Image.open(image_file)

    # Convert to grayscale
    image = image.convert("L")

    # Increase sharpness
    enhancer = ImageEnhance.Sharpness(image)
    image = enhancer.enhance(2)

    # Increase contrast
    contrast = ImageEnhance.Contrast(image)
    image = contrast.enhance(2)

    # Apply filter
    image = image.filter(ImageFilter.SHARPEN)

    # OCR extraction
    text = pytesseract.image_to_string(image)

    return text