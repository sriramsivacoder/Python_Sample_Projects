import pytesseract
from PIL import Image
image=Image.open("A:\Download\id card.jpeg")
x=pytesseract.image_to_string(image)
print(x)


