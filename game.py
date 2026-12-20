import random
import state
import functions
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
    def index(self,i,j):
        return self.board[i][j]
    def update(self,i,j,value):
        self.board[i][j] = value
    def get_row(self,i):
        return self.board[i]
class Game:
    def __init__(self,row=12,col=4,steps=None,code=None,state="None"):
        self.row = row
        self.col = col
        self.state = state
        self.code = code
        self.board = Board(self.row,self.col)
        self.keyPegs = Board(self.row,2)
        self.step = 0
        self.steps = []
        self.undo = []
        self.guess_count = 0
        self.select_state = 0
        self.selected = None
        self.guess_state = "Check"
        if steps is None:
            pass
        else:
            for step in steps:
                self.step += 1
                self.steps.append(step)
    @property
    def current_row(self):
        return self.row-self.guess_count-1
    def guess_validation(self,guess):
        if len(guess) == len(self.code):
            return True
        return False
    def compare(self):
        guess = self.board.get_row(self.current_row)
        if self.code is None:
            return False
        for peg in guess:
            if peg == -1:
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
                    code_check[j] = 1
                    correct_colour_only += 1
        return (correct_colour_and_position,correct_colour_only)
    def update_board(self,row,col,new_colour):
        ori_colour = self.board.index(row,col)
        if ori_colour == new_colour:
            return
        self.board.update(row,col,new_colour)
        self.guess_state = "Enter"
        self.step += 1
        self.steps.append((f"self.board[{row}][{col}]={new_colour}",f"self.board[{row}][{col}]={ori_colour}"))
    def reveal_score(self):
        if not(score := self.compare()):
            return False
        self.keyPegs.update(self.current_row,0,score[0])
        self.keyPegs.update(self.current_row,1,score[1])
        self.step += 1
        self.steps.append((f"self.keyPegs[{self.guess_count}][0],self.keyPegs[{self.guess_count}][1] = {score}",f"self.keyPegs[{self.guess_count}][0] = -1\n,self.keyPegs[{self.guess_count}][1] = -1"))
        self.guess_count += 1
        if score[0] == self.col:
            self.state = "Win"
            state.current_screen = "GameOverScreen"
        elif self.guess_count == self.row:
            self.state = "Lose"
            state.current_screen = "GameOverScreen"
    def generate_random_code(self,allow_duplicate):
        no_of_colour = len(state.colours)-1
        if allow_duplicate:
            self.code = random.choices(range(1,no_of_colour+1),k=state.col)
        else:
            self.code = random.sample(range(1,no_of_colour+1),k=state.col)
        print("code:",self.code)
    @classmethod
    def new_game(cls):
        newGame = cls(row=state.row,col=state.col,steps=None,code=None,state="None")
        newGame.generate_random_code(state.allow_duplicates)
        return newGame