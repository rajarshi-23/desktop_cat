from cat128 import *
sheet=Image.new('RGB',(912,608),'#b4cacc')
d=ImageDraw.Draw(sheet)
for i,coat in enumerate(coats):
    cat=render(coat,['Green','Amber','Blue','Hazel','Copper','Green'][i],'Blue' if i==4 else None)
    cat.save(out/(coat.lower().replace(" ","_")+"_sample_128.png"))
    x,y=i%3*304,i//3*304
    sheet.paste(cat.resize((256,256),Image.Resampling.NEAREST),(x+24,y+6),cat.resize((256,256),Image.Resampling.NEAREST))
    d.text((x+152,y+278),coat,fill=ink,anchor='mm')
    for tail in tails(coat):
        for layout in (1,2):
            a=render(coat,tail=tail,style=layout)
            assert a.size==(128,128) and a.mode=='RGBA' and a.getbbox()[3]==120
for l in eyes:
    for r in eyes: render(left=l,right=r)
try: render('Ginger',tail='Black solid')
except ValueError: pass
else: raise AssertionError
sheet.save(out/'cat_coats_128.png')
