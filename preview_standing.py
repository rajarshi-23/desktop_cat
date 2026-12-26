from standing96 import *
sheet=Image.new('RGB',(900,620),'#accbc9')
for i,c in enumerate(coats):
    im=render(c,list(eyes)[i%5])
    x,y=300*(i%3),310*(i//3)
    tile=im.resize((288,288),Image.Resampling.NEAREST)
    sheet.paste(tile,(x+6,y),tile)
    ImageDraw.Draw(sheet).text((x+150,y+292),c,anchor='mm',fill=outline)
sheet.save('standing_coats.png')
