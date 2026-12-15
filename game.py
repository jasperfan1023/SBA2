class Board:
    def __init__(self,row=12,col=4,board=None):
        if board is None:
            self.row = row
            self.col = col
            self.board = [[-1]*self.col for i in range(self.row)]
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
    def __init__(self,row=12,col=4,steps=None,code=None):
        self.row = row
        self.col = col
        self.code = code
        self.board = Board(self.row,self.col)
        self.keyPegs = Board(self.row,2)
        self.step = 0
        self.steps = []
        if steps is None:
            pass
        else:
            for step in steps:
                self.step += 1
                self.steps.append(step)
    def guess_validation(self,guess):
        if len(guess) == len(self.code):
            return True
        return False
    def compare(self,guess):
        if self.code is None:
            return False
        length = len(guess)
        guess_check = [0]*length
        code_check = [0]*length
        correct_colour_and_position = 0
        correct_colour_only = 0
        for i in range(length):
            if guess[i] == self.code[i]:
                guess_check[i] = 1
                code_check[i] = 1
                correct_colour_and_position += 1
        for i in range(length):
            for j in range(length):
                if guess_check[i] == 0 and code_check[j] == 0 and guess[i] == self.code[j]:
                    guess_check[i] = 1
                    code_check[j] = 0
                    correct_colour_only += 1
        return (correct_colour_and_position,correct_colour_only)
game = Game(code=[0,1,2,3])
while True:
    guess = list(map(int,input().split()))
    print(game.compare(guess))
