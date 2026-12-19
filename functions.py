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
def distribute(size1,pos1,size2,total_num,index,pad=(0,0),resize=False):
    x1,y1 = size1
    x2,y2 = size2
    x3,y3 = pad
    x4,y4 = pos1
    x5,y5 = total_num
    x6,y6 = index
    if resize:
        size3 = ((x1-x3*(x5+1))/x5,(y1-y3*(y5+1))/y5)
        size4,pos2 = resize(size2,size3)
        x7 = x3 + (x3+size3[0])*x6 + pos2[0]
        y7 = y3 + (y3+size3[1])*y6 + pos2[1]
        return (x7,y7),size4

    else:
        x3 = (x1-x5*x2)/(x5+1)
        y3 = (y1-y5*y2)/(y5+1)
        x7 = x4+x3+(x3+x2)*x6
        y7 = y4+y3+(y3+y2)*y6
        return (x7,y7),(x2,y2)

def weighted_distribute(items,size1,pos1):
    total_weight = 0
    for item in items:
        total_weight += item.weight
    


class Timer:
    def __init__(self):
        self.time = 0 #in milisceonds
    @property
    def paused(self):
        return True
    @property
    def time_in_seconds(self):
        return self.time//1000
    def update(self,dt):
        if self.paused:
            return
        self.time += dt
    @property
    def minute(self):
        return self.time_in_seconds//60
    @property
    def second(self):
        return self.time_in_seconds%60