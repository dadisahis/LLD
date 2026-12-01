from enum import Enum
from typing import List
import random
class GameStatus(Enum):
    INIT="1"
    IN_PROGRESS="2"
    WON="3"

class Player:
    def __init__(self, name):
        self.name = name
        self.position = 0
    def move_to(self, pos):
        self.position = pos

class Board:
    def __init__(self, l=100):
        if l<1:
            raise ValueError("Length should be greater than 0")
        self.length = l
        self.jumps = {}
    def add_jump(self, start, end):
        if start >1 and start<self.length-1 and end>0 and end<=self.length and  start!=end:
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
            else:
                raise ValueError(f"Error, {start}: position is already configured for a jump")
        else:
            raise ValueError("Error, This is an Invalid Jump config")
    def get_destination(self, pos):
        if pos in self.jumps:
            print(f"You have inccured a {self.jumps[pos]['type']}")
            return self.jumps[pos]["end_pos"]
        return pos


class Dice:
    def roll(self):
        return random.randint(1, 6)

class Game:
    def __init__(self, board: Board, players: List[Player], dice:Dice):
        self.board = board
        self.players=players
        self.dice = dice
        self.status = GameStatus.INIT
        self.curr_id = 0
    def move_player(self, player: Player, pos):
        player.move_to(pos)
    def set_game_status(self, status: GameStatus):
        self.status = status
    def switch_player(self):
        self.curr_id = (self.curr_id + 1)%len(self.players)
    def play_turn(self):
        curr = self.players[self.curr_id]
        dice_roll = self.dice.roll()
        new_pos = curr.position + dice_roll
        if new_pos <= self.board.length:
            new_pos = self.board.get_destination(new_pos)
            self.move_player(curr, new_pos)

        print(curr.name, curr.position)
        if curr.position == self.board.length:
            print(f"Congrats! {curr.name} has won the game")
            self.set_game_status(GameStatus.WON)
            return
        self.switch_player()
        
        

            
def main():
    try:

        board = Board()
        board.add_jump(5, 25)
        board.add_jump(99, 4)
        board.add_jump(18, 95)
        board.add_jump(45, 12)
        board.add_jump(45, 90)
        game = Game(board, [Player("Adi"), Player("Anu"), Player("Meera")], Dice())
        while game.status != GameStatus.WON:
            game.play_turn()
    except Exception as e:
        print(e)

if __name__=="__main__":
    main()