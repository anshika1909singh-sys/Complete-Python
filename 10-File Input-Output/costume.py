import sys
# Pillow Library is used for image
from PIL import Image

images = []

for arg in sys.argv[1:]:
    image = Image.open(arg)
    images.append(image)

images[0].save(
    "costumes.gif", save_all =True, append_images=[images[1]], duration=200, loop=0
)


"""
Use

cd "10-File Input-Output"
python costume.py costume1.gif costume2.gif
in terminal to run it
"""