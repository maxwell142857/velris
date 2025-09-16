def matchShades(mount_type, picture):
    # picture: w*h image of the window 

    if mount_type == "inside":
        # wt, wm, wb: window width measured at top, middle, bottom
        # width = min(wt, wm, wb)  

        # # hl, hm, hr: window height measured at left, middle, right
        # height = min(hl, hm, hr)  

        fillCurtain(w, h)

    elif mount_type == "outside":
        # l: extra length to add on each side for mounting brackets (recommended 1.5 inches)
        # w, h: actual window width and height
        width = w + 2 * l
        height = h + 2 * l  

        fillCurtain(width, height)