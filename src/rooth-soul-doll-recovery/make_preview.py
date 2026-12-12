from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import sys
a=Image.new('RGB',(480,3*187+32),'#131928')
d=ImageDraw.Draw(a);font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',13)
d.text((8,9),'Legendz | mGBA development captures (240 × 160)',font=font,fill='#e8f4ff')
for i,(file,cap) in enumerate(zip(sys.argv[2:],('Rooth Area arrival','Lakeside House after restart','Nezad rental confirmation','Free rental: 100 coins retained','Native Auto-Quest departure','Cold Continue after reward'),strict=True)):
    x=i%2*240; y=32+i//2*187
    im=Image.open(file).convert('RGB');assert im.size==(240,160)
    a.paste(im,(x,y));d.text((x+7,y+164),cap,font=font,fill='#e8f4ff')
a.save(sys.argv[1],optimize=True)
