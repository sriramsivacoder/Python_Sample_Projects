from PIL import Image
im=Image.open("Sample Certificate for InterShip.png")

im.rotate(180,expand=True)
im.save("resizedImage.png")

