class Timer:
    def __init__(self,start_time=0):
        self.time = start_time #in milisceonds
        self.paused = True
    def pause(self):
        self.paused = True
    def resume(self):
        self.paused = False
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
    def reset(self,start_time=0):
        self.time = start_time
    def get_time(self):
        return f"{self.minute}-{self.second}"