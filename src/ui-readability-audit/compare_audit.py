"""Compare paired 240x160 mGBA captures, not modified emulator frames."""
from pathlib import Path
from PIL import Image,ImageChops

wanted = {
    'wisp': (60,142,240,160),
    'battle': (28,0,119,19),
    'help': (28,0,119,19),
    **{f'sort{i}': (149,7,229,19) for i in range(1,5)},
}
untouched = ('title','xp','lind','crab','care','details','entry','wisp-hud')
def compare():
    for name in (*wanted,*untouched):
        images=[Image.open(Path('qa',f'{phase}-{name}.png')).convert('RGB') for phase in ('old','new')]
        assert all(im.size==(240,160) for im in images)
        bbox=ImageChops.difference(*images).getbbox()
        if name in wanted:
            x,y,r,b=wanted[name]
            assert bbox and x<=bbox[0]<bbox[2]<=r and y<=bbox[1]<bbox[3]<=b,(name,bbox)
        else:
            assert bbox is None,(name,bbox)
        print(name,bbox)
if __name__=='__main__':compare()
