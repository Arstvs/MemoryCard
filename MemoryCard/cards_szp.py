import random

class CardSZP:
    def __init__(self, content):
        self.content = content  
        self.revealed = False
        self.matched = False


emoji_pairs = ["🐶", "🐱", "🍎", "🌟", "🚗", "⚽"]
cards_data = []

for emoji in emoji_pairs:
    cards_data.append(emoji)
    cards_data.append(emoji)

cards = [CardSZP(content) for content in cards_data]

random.shuffle(cards)

for i, card in enumerate(cards):
    print(f"Kártya {i+1}: {card.content}")
