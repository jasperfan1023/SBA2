import game
import screens
import pygame
from calculations import *
from timer import Timer
from UITemplates import Board,ColourPlate,Code,LeaderboardRecord
import json
import sqlite3
from datetime import datetime
import uuid
class GameManager:
    def __init__(self):
        self.game = None
        self.past_game = None
        self.load_settings()
        self.current_screen = "StartScreen"
        self.screen = pygame.display.set_mode((500,500),pygame.RESIZABLE)
        self.screens = {
                        "StartScreen": screens.StartScreen(self),
                        "GameScreen": screens.GameScreen(self),
                        "SettingScreen": screens.SettingScreen(self),
                        "PausedScreen": screens.PausedScreen(self),
                        "GameOverScreen": screens.GameOverScreen(self),
                        "LeaderboardScreen": screens.LeaderboardScreen(self),
                        "TutorialScreen": screens.TutorialScreen(self)
                        }
        pygame.display.set_caption("Mastermind")
        self.clock = pygame.time.Clock()
        self.dt = 0 
        self.mouse_pos = (-1,-1)
        self.timer = Timer()
        self.load_game()
        self.selected_peg = None
        self.select_state = 0
    @property
    def get_screen(self):
        return self.screens[self.current_screen]
    def loop(self):
        if len(self.settings["colours"]) < self.settings["col"]:
            self.settings["allow_duplicates"] = True
        canva = self.get_screen
        self.mouse_pos = mouse_pos_cal(canva.get_size(),self.screen.get_size(),pygame.mouse.get_pos())
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.save_and_quit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                canva.onClick()
        self.screen.fill("#AEC6FF")
        canva.loop()
        width,height,x,y = resizing(canva.get_size(),self.screen.get_size())
        self.screen.blit(pygame.transform.smoothscale(canva,(width,height)),(x,y))
        pygame.display.flip()
        self.dt = self.clock.tick(60)
        self.timer.update(self.dt)



    def new_game(self):
        self.game = game.Game(self)
        self.changeScreen("GameScreen")
        self.screens["GameScreen"].items["Board"] = Board(manager=self)
        self.screens["GameScreen"].items["ColourPlate"] = ColourPlate(manager=self,get_value=self.get_selected)
        self.timer.reset()
        self.timer.resume()
        self.select_state = 0
        self.selected_peg = None
    def changeScreen(self,target):
        self.current_screen = target
    def pause_game(self):
        self.timer.pause()
        if self.game.state != "Playing":
            self.changeScreen("GameOverScreen")
        else:
            self.changeScreen("PausedScreen")
    def continue_game(self):
        if self.game.state == "Playing":
            self.timer.resume()
        self.changeScreen("GameScreen")
    def get_timer_time(self):
        return (self.timer.minute,self.timer.second)
    def have_past_game(self):
        if self.past_game == None and (self.game == None or self.game.state != "Playing"):
            return False
        return True
    def gameover_message(self):
        if self.game == None or self.game.state == "Playing":
            return ""
        if self.game.state == "Win":
            return "You win!! The code is:"
        if self.game.state == "Lose":
            return "You lose... The code is:"
    def gameover_message2(self):
        if self.game == None or self.game.state == "Playing":
            return ""
        if self.game.state == "Win":
            if self.game.guess_count == 1:
                return "YOU GUESS IT In\n*ONE* GUESS!!!"
            else:
                return f"You guess it in {self.game.guess_count} guesses"
        if self.game.state == "Lose":
            return "Try harder next time..."
    def dump_current_game(self):
        return {
            "board": [self.game.board.get_row(i) for i in range(self.game.row)],
            "keyPegs": [self.game.keyPegs.get_row(i) for i in range(self.game.row)],
            "guess_count": self.game.guess_count,
            "colours": self.game.colours,
            "code": self.game.code,
            "row": self.game.row,
            "col": self.game.col,
            "allow_duplicate": self.game.allow_duplicate,
            "time": self.timer.time
        }
    def save_and_quit(self):
        self.savesettings()
        if self.game == None:
            exit()
        with open("save.json","w") as file:
            if self.game.state == "Playing":
                json.dump(self.dump_current_game(),file)
            else:
                json.dump({},file)
        exit()
    def finish_settings(self):
        self.savesettings()
        self.changeScreen("StartScreen")
    def savesettings(self):
        with open("settings.json","w") as file:
            json.dump(self.settings,file)
    def load_settings(self):
        try:
            with open("settings.json","r") as file:
                self.settings = json.load(file)
                if not isinstance(self.settings["row"],int):
                    raise Exception
                if not isinstance(self.settings["col"],int):
                    raise Exception
                if not isinstance(self.settings["allow_duplicates"],bool):
                    raise Exception
                if not isinstance(self.settings["colours"],list):
                    raise Exception
                if not isinstance(self.settings["win_streak"],int):
                    raise Exception
                if not isinstance(self.settings["Numbered_Pegs"],bool):
                     raise Exception
                if 1 > self.settings["row"]:
                    raise Exception
                if 1 > self.settings["col"]:
                    raise Exception
        except:
            self.settings = {
                        "row": 12,
                        "col": 4,
                        "allow_duplicates": False,
                        "colours": ["#FF0000",
                                    "#FFA500",
                                    "#D5D50D",
                                    "#3AD83A",
                                    "#87CEEB",
                                    "#0000FF",
                                    "#8F00FF",
                                    "#FFC0CB"],
                        "win_streak": 0,
                        "Numbered_Pegs": False
                    }
    def load_game(self):
        try:
            with open("save.json","r") as file:
                self.data = json.load(file)
                self.past_game = game.Game.build_from_data(self.data,self)
        except:
            self.past_game = None
            self.data = None
    def resume_game(self):
        if self.game == None:
            self.game = self.past_game
            self.changeScreen("GameScreen")
            self.screens["GameScreen"].items["Board"] = Board(manager=self)
            self.screens["GameScreen"].items["ColourPlate"] = ColourPlate(manager=self,get_value=self.get_selected)
            self.timer.reset(self.data["time"])
            self.timer.resume()
            self.select_state = 0
            self.selected_peg = None
            self.past_game = None
        else:
            self.changeScreen("GameScreen")
            self.timer.resume()
    def home(self):
        self.timer.pause()
        self.changeScreen("StartScreen")
    def tutorial(self):
        self.timer.pause()
        self.changeScreen("TutorialScreen")
    def select_peg(self,peg):
        self.selected_peg = peg
        self.select_state = 1
    def get_selected(self):
        if self.select_state == 1:
            return self.selected_peg
        return None
    def changeColour(self,value):
        if self.select_state == 1:
            self.game.board.update(*self.selected_peg.index,value)
            self.select_state = 0
    def get_colour(self,index):
        if self.settings["Numbered_Pegs"]:
            return self.game.get_colour(index)
        else:
            return ("",self.game.get_colour(index)[1])
    def isCurrentRow(self,row):
        return row == self.game.current_row
    def guess(self):
        self.game.make_guess()
        if self.game.state != "Playing":
            self.timer.pause()
            self.gameOver()
    def isGuessValid(self):
        return self.game.isGuessValid()
    def isPegNumbered(self):
        return self.settings["Numbered_Pegs"]
    def gameOver(self):
        self.store_game_history()
        self.timer.pause()
        if self.game.state == "Win":
            self.settings["win_streak"] += 1
        else:
            self.settings["win_streak"] = 0
        if self.settings["Numbered_Pegs"]:
            colours=self.game.get_code_numbered()
        else:
            colours=self.game.get_code()
        self.screens["GameOverScreen"].items["Code"] = Code(colours=colours,draw=(0,0,0,0))
        self.changeScreen("GameOverScreen")
    def get_win_streak(self):
        return self.settings["win_streak"]
    def get_keyPeg(self,index):
        row,col = index
        black,white = self.game.keyPegs.get_row(row)
        if col < black:
            return "#000000"
        if col < black + white:
            return "#FFFFFF"
        return "#CDC8C6"
    def increaseRow(self):
        self.settings["row"] += 1
    def decreaseRow(self):
        self.settings["row"] -= 1
    def isRowMax(self):
        return self.settings["row"] < 16
    def currentRow(self):
        return self.settings["row"]
    def isRowMin(self):
        return self.settings["row"] > 1
    def increaseCol(self):
        self.settings["col"] += 1
    def decreaseCol(self):
        self.settings["col"] -= 1
    def isColMax(self):
        return self.settings["col"] < 8
    def isColMin(self):
        return self.settings["col"] > 1
    def currentCol(self):
        return self.settings["col"]
    def toggle_numbered_pegs(self):
        self.settings["Numbered_Pegs"] = not self.settings["Numbered_Pegs"]
    def isDuplicateAllowed(self):
        return self.settings["allow_duplicates"]
    def toggle_allow_duplicates(self):
        self.settings["allow_duplicates"] = not self.settings["allow_duplicates"]

    def store_game_history(self):
        con = sqlite3.connect("game.db")
        try:
            gameID = str(uuid.uuid4())
            code_length = self.game.col
            guess_count = self.game.guess_count
            if self.game.state == "Win":
                time_spent = self.timer.time
            else:
                time_spent = None
            time_now = datetime.now().isoformat()
            
            cursor = con.cursor()
            cursor.execute("""
                        CREATE TABLE IF NOT EXISTS GAME
                        (ID TEXT PRIMARY KEY,
                        CODE_LENGTH INTEGER NOT NULL,
                        GUESS_COUNT INTERGER,
                        TIME_SPENT INTEGER,
                        FINISH_TIME DATE)
                        """)
            cursor.execute("""
                        INSERT INTO GAME VALUES
                        (?,?,?,?,?)
                        """,
                        (gameID,code_length,guess_count,time_spent,time_now)
                        )
            con.commit()
        except:
            pass
        finally:
            con.close()
    def open_leaderboard(self):
        self.refresh_leaderboard()
        self.changeScreen("LeaderboardScreen")
    def refresh_leaderboard(self):
        con = sqlite3.connect("game.db")
        try:
            cursor = con.cursor()
            cursor.execute("""
                        SELECT * FROM GAME ORDER BY TIME_SPENT ASC NULLS LAST LIMIT 10
                        """)
            records = cursor.fetchall()
            for i,record in enumerate(records):
                self.screens["LeaderboardScreen"].items["Leaderboard"].records[f"record{i}"] = \
                LeaderboardRecord(
                    rank = i+1,
                    date = record[4],
                    ts = record[3],
                    rect = (0,300+180*i,1440,180),
                    id = record[0],
                    onClick = self.delete_record
                )
            for i in range(len(records),10):
                self.screens["LeaderboardScreen"].items["Leaderboard"].records[f"record{i}"] = None
        except:
            pass
        finally:
            con.close()
    def delete_record(self,id):
        con = sqlite3.connect("game.db")
        print(id)
        try:
            cursor = con.cursor()
            cursor.execute("""
                        DELETE FROM GAME WHERE ID = ?
                        """,
                        (id,) 
                        )
            con.commit()
        except:
            pass
        finally:
            con.close()
        self.refresh_leaderboard()

    

        






