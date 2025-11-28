
import random
from cards_szp import CardSZP

class MemoryGameSZP:
    def __init__(self, rows=4, cols=4):
        self.rows = rows
        self.cols = cols

        
        emoji_pairs = ["🐶","🐱","🍎","🌟","🚗","⚽","🍔","🎵"]
        cards_data = []
        for emoji in emoji_pairs:
            cards_data.append(emoji)
            cards_data.append(emoji)  

        random.shuffle(cards_data)

      
        self.board = []
        idx = 0
        for r in range(rows):
            row = []
            for c in range(cols):
                row.append(CardSZP(cards_data[idx]))
                idx += 1
            self.board.append(row)

    def check_win(self):
        for row in self.board:
            for card in row:
                if not card.matched:
                    return False
        return True
