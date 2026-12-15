class Board:
    def __init__(self,board=None):
        if board is None:
            self.row = 12
            self.col = 4
            self.board = [[0]*self.col for i in range(self.row)]
        else:
            self.board = board
            self.row = len(board)
            self.col = len(board[0])
    def __str__(self):
        string = ""
        for i in range(self.row):
            string += " ".join(map(str,self.board[i])) + "\n"
        return string
    def __repr__(self):
        row = ["["+",".join(map(str,self.board[i])) + "]" for i in range(self.row)]
        return (f"Board(board=["+",".join(map(str,row))+"])")
class Game:
    def __init__(self,steps=None,code=None):
        self.board = Board()
        self.keyPegs = Board()
        self.step = 0
        self.steps = []
        if steps is None:
            pass
        else:
            for step in steps:
                self.step += 1
                self.steps.append(step)