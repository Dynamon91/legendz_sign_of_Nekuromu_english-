"""Validate the field menu screenshots captured with a fixed route in mGBA."""
import argparse
from pathlib import Path
from PIL import Image, ImageChops

LABEL = (40, 129, 137, 142)

def rgb(p):
    im = Image.open(p).convert('RGB')
    assert im.size == (240,160), p
    return im

def outside(before, after):
    delta = ImageChops.difference(before, after)
    delta.paste((0,0,0), LABEL)
    return delta.getbbox()

def verify(root):
    live = rgb(root/'live.png')
    stock = rgb(root/'stock-200.png')
    assert outside(stock, live) is None
    assert live.crop(LABEL).tobytes() != stock.crop(LABEL).tobytes()
    crops = set()
    for i in range(87):
        sample = rgb(root/'rendered'/f'{i}.png')
        assert outside(live, sample) is None, i
        crop = sample.crop(LABEL).tobytes()
        assert crop not in crops, i
        crops.add(crop)
        if i == 3:
            assert sample.tobytes() == live.tobytes()
        # The tile background scrolls; compare the two color masks of the text.
    a = live.crop(LABEL)
    b = rgb(root/"reopen.png").crop(LABEL)
    colors = {(255, 250, 255), (65, 64, 65)}
    pixels = lambda im: [p if p in colors else None for p in im.getdata()]
    assert pixels(a) == pixels(b)
    print('87 distinct labels; all changed pixels confined to the location row.')

if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('capture_dir', type=Path)
    verify(p.parse_args().capture_dir)
