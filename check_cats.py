from cat64 import *
sheet=Image.new('RGB',(684,480),'#b4cacc')
d=ImageDraw.Draw(sheet)
for i,coat in enumerate(coats):
    cat=render(coat,['Green','Amber','Blue','Hazel','Copper','Green'][i],'Blue' if i==4 else None)
    x,y=i%3*228,i//3*240
    sheet.paste(cat.resize((192,192),Image.Resampling.NEAREST),(x+18,y+6),cat.resize((192,192),Image.Resampling.NEAREST))
    d.text((x+114,y+214),coat,fill=ink,anchor='mm')
    for tail in tails(coat):
        for layout in (1,2):
            a=render(coat,tail=tail,style=layout)
            assert a.size==(64,64) and a.mode=='RGBA' and a.getbbox()[3]==60
for l in eyes:
    for r in eyes: render(left=l,right=r)
try: render('Ginger',tail='Black solid')
except ValueError: pass
else: raise AssertionError
sheet.save(out/'cat_coats.png')
