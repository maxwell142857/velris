def getFullness():
# The ratio between fabric coverage width and the width you wanted to cover over your curtain track or rod. 
# When curtains are crafted with more fabric amount for extra fullness, 
# they create pretty waves gathering at the top.

# 1X Fullness: Completely flat. Not recommended.

# 1.5X Fullness: This is not full enough unless you are just covering the window and never shutting the curtains.

# 2.0X Fullness: What we highly recommend. Being practical for a nice pleated look.

# 2.5X Fullness: Features a lush look full of rich pleats. Sheer curtains live out loud with this style.

def getBottom():
# 1/2" Above the Floor: 1/2" off the floor. Crisp look. 

# Kiss the Floor: Floor length, brushing the floor with a streamlined effect. 

# Puddling 2-4": puddling on the floor.

def getPanelType():
# Split Panel: Two equal pieces divided from one, 
# width also automatically divided into two. Open in the middle.

# Single Panel: A single piece of curtain that is one way draw, 
# allowing open to the left or right. 
# Also for decorative use, serving as a stationary panel.

def matchCurtains(curtainsType, picture, panelQuantity,fullness:getFullness(),bottom:getBottom(),panelType:getPanelType()):
    # picture: w*h image of the window 

    # l is about about 6-15" 
    rodLength = w+l*2
    placeRod() # place the rod as close to the ceiling

    if curtainsType == 'FlatTop':
        # Flat Top (Grommet, Rod Pocket, Back Tab)
        PanelWidth = rodLength*fullness/panelQuantity
        PanelLength = 'Top part above the rod + Top of the rod to floor'+bottom
    elif curtainsType == 'PleatedTop':
        # Pleated Top (Pinch Pleat - Double/Triple, Euro Pleat - Double/Triple)
        PanelWidth = rodLength/panelQuantity
        # Here, you need to leave space for the length of the hooks.
        PanelLength = 'Curtain top where you want it to be to the floor'+bottom
    elif curtainsType == 'RippleFold':
        PanelWidth = rodLength/panelQuantity
        # special case:Curtain Stack Back
        PanelLength = 'Bottom of the track to floor'+bottom
    
    fillCurtain(PanelWidth, PanelLength,panelQuantity)