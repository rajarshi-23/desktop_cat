"""Coat palettes, eye colors and compatible tail choices."""



eyes={'Green':('#348469','#96ec95'),'Amber':('#c37219','#ffdc57'),
      'Blue':('#2773b5','#67dcff'),'Copper':('#aa4322','#ff9951'),
      'Hazel':('#7a8539','#dbc958')}
coats={'Ginger':('Ginger',),'Black':('Black',),'White':('White',),
       'Black and white':('Black','White'),'Calico':('Brown','Black','White'),
       'Gray tabby':('Gray',)}


def tails(coat):
    """Map Studio labels to the color and pattern used by the tail artists."""
    options = {}
    for color in coats[coat]:
        options[f"{color} solid"] = (color, "solid")
        if color in ("Gray", "Ginger", "Brown"):
            options[f"{color} rings"] = (color, "rings")
        if color != "White" and coat != "Black":
            options[f"{color} white tip"] = (color, "tip")
            if color != "Black":
                options[f"{color} rings and white tip"] = (color, "both")
    return options


def default_tail(coat):
    color = coats[coat][0]
    pattern = "rings and white tip" if coat in ("Ginger", "Gray tabby") else "solid"
    return f"{color} {pattern}"


# Each part has a local coat mask. The same light and shadow follow every color.
SEATED_WHITE = "Seated white"
TOE = 7
tones={
 'Ginger':('#ae4222','#d65724','#f88730','#ffb743','#ffdfa1','#fff3d3'),
 'Gray':('#45445d','#585976','#888ea9','#b1bfd4','#dfe6ef','#fffafa'),
 'Brown':('#713421','#974222','#c06a32','#e58a42','#db803b','#ef9a51'),
 'Black':('#302e46','#39364e','#42425c','#71738e','#53546d','#64657f'),
 # Cool midtones separate the seated legs from the white bib and paws.
 SEATED_WHITE:('#91869e','#afa4bd','#ebe6e7','#fffdf9','#fffaf7','#ffffff'),
 'White':('#aca2b9','#cfc8d6','#f5eee9','#fffdf5','#fff7f2','#ffffff')}
outline='#311e32'
