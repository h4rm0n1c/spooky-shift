"""Make a deterministic illustration without downloading video."""
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

from decode import decode

mask = Image.new('1', (320, 180))
pen = ImageDraw.Draw(mask)
pen.ellipse((98, 28, 222, 152), fill=1)
pen.ellipse((124, 54, 196, 126), fill=0)
a = np.random.default_rng(42).integers(0, 2, (180, 320), dtype=np.uint8)*255
b = np.where(mask, np.roll(a, 4, 1), np.roll(a, -4, 1))
shift, residual = decode(a, b)
print(shift)
panels = [a, np.abs(a.astype(int)-b), residual]
with open('example.png', 'xb') as output:
    Image.fromarray(np.hstack(panels).astype('uint8')).filter(
        ImageFilter.GaussianBlur(1)).save(output, format='PNG')
