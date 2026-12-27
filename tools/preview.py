from PIL import Image, ImageDraw
from desktop_cat.rendering.sprite_generator import coats, eyes, outline, render
sheet=Image.new('RGB',(900,620),'#accbc9')
desktops = Image.new('RGB', (112 * len(coats), 224), '#fbf7ef')
desktops.paste('#191925', (0, 112, desktops.width, 224))
for i,c in enumerate(coats):
    eye = list(eyes)[i % len(eyes)]
    im = render(c, eye)
    left = render(c, eye, facing='Left')
    desktops.paste(im, (112 * i + 8, 8), im)
    desktops.paste(left, (112 * i + 8, 120), left)
    x,y=300*(i%3),310*(i//3)
    tile=im.resize((288,288),Image.Resampling.NEAREST)
    sheet.paste(tile,(x+6,y),tile)
    ImageDraw.Draw(sheet).text((x+150,y+292),c,anchor='mm',fill=outline)
sheet.save('previews/standing_coats.png')
desktops.save('previews/standing_desktops.png')
render().save('previews/standing_ginger_96.png')
