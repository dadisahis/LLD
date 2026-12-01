class Board:
    def __init__(self, l=100):
        self.length = l
        self.jumps = {}
    def add_jump(self, start, end):
        if start >0 and start<self.length and end>0 and end<self.length and  start!=end:
            if start not in self.jumps.keys():
                if start > end:
                    self.jumps[start] = {
                        "end_pos": end,
                        "type": "snake"
                    }
                else:
                    self.jumps[start] = {
                        "end_pos": end,
                        "type": "ladder"
                    }
    def get_destination(self, pos):
        if pos in self.jumps:
            print(f"You have inccured a {self.jumps[pos]["type"]}")
            return self.jumps[pos]["end_pos"]


