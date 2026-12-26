from standing96 import *
import standing96_v1
sheet=Image.new('RGB',(650,432),'#c1d7d4')
d=ImageDraw.Draw(sheet)
for i,(name,module) in enumerate([('Previous',standing96_v1),('Revised',__import__('standing96'))]):
    im=module.render()
    tile=im.resize((288,288),Image.Resampling.NEAREST)
    x=162+325*i
    sheet.paste(tile,(x-144,6),tile)
    sheet.paste(im,(x-48,290),im)
    d.text((x,404),name,anchor='mm',fill=outline)
sheet.save('stance_comparison.png')
