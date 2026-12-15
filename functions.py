def resizing(size1,size2):
    x1,y1 = size1
    x2,y2 = size2
    x_scale = x2/x1
    y_scale = y2/y1
    scale = min(x_scale,y_scale)
    x1 *= scale
    y1 *= scale
    x_pos = (x2-x1)/2
    y_pos = (y2-y1)/2
    return (x1,y1),(x_pos,y_pos)
def mouse_pos_cal(size1,size2,pos):
    x1,y1 = size1
    x2,y2 = size2
    x3,y3 = pos
    size3,pos2 = resizing(size1,size2)
    x4,y4 = size3
    x5,y5 = pos2
    x6 = (x3-x5)*x1/x4
    y6 = (y3-y5)*y1/y4
    return (x6,y6)

