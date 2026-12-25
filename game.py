import random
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
    def index(self,i,j):
        return self.board[i][j]
    def update(self,i,j,value):
        self.board[i][j] = value
    def get_row(self,i):
        return self.board[i]




class Game:
    def __init__(self,manager,load_data=False):
        if load_data == False:
            self.row = manager.settings["row"]
            self.col = manager.settings["col"]
            self.colours = manager.settings["colours"]
            self.allow_duplicate = manager.settings["allow_duplicates"]
            self.generate_random_code(self.colours,self.col,self.allow_duplicate)
            self.board = Board(self.row,self.col)
            self.keyPegs = Board(self.row,2)
            self.guess_count = 0
    @property
    def current_row(self):
        return self.row-self.guess_count-1
    @property
    def state(self):
        if self.current_row < self.row-1 and self.keyPegs.index(self.current_row+1,0) == self.col:
            return "Win"
        if self.guess_count == self.row:
            return "Lose"
        return "Playing"

    
    def generate_random_code(self,colours,length,allow_duplicate):
        no_of_colours = len(colours)
        if allow_duplicate:
            self.code = random.choices(range(no_of_colours),k=length)
        else:
            self.code = random.sample(range(no_of_colours),k=length)
        print(self.code)
    def isGuessValid(self):
            if self.state != "Playing":
                return False
            guess = self.board.get_row(self.current_row)
            length = self.col
            '''if not self.allow_duplicate:
                if len(set(guess)) != length:
                    return False'''
            if len(guess) != length:
                return False
            if self.code is None:
                return False
            for peg in guess:
                if peg == -1:
                    return False
            return True
    def compare(self):
            guess = self.board.get_row(self.current_row)
            length = self.col
            if not self.isGuessValid():
                return False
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
                        code_check[j] = 1
                        correct_colour_only += 1
            return (correct_colour_and_position,correct_colour_only)
    def make_guess(self):
        if not(score := self.compare()):
            return False
        self.keyPegs.update(self.current_row,0,score[0])
        self.keyPegs.update(self.current_row,1,score[1])
        self.guess_count += 1

    def get_colour(self,index):
        value = self.board.index(*index)
        if value not in range(len(self.colours)):
            return ("","#CDC8C6")
        else:
            return (f"{value+1}",self.colours[value])
    def get_code_numbered(self):
        return [(self.colours[i],str(i+1)) for i in self.code]
    def get_code(self):
        return [(self.colours[i],"") for i in self.code]


    @classmethod
    def build_from_data(cls,data,manager):
        t = cls(manager,True)
        t.row = data["row"]
        t.col = data["col"]
        t.colours = data["colours"]
        t.allow_duplicate = data["allow_duplicate"]
        t.board = Board(t.row,t.col,data["board"])
        t.keyPegs = Board(t.row,t.col,data["keyPegs"])
        t.code = data["code"]
        t.guess_count = data["guess_count"]
        return t