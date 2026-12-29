#screenshot 1
"""
import random

def display(pile):
  for card in pile:
    print(card)

def shuffle(pile):
  random.shuffle(pile)
  return pile

deck = [
  "card1",
  "card2",
  "card3",
  "card4",
  "card5",
  "card6",
  "card7",
  "card8"
]

shuffledDeck = shuffle(deck)
display(shuffledDeck)
"""

def display(pile):
  for card in pile:
    print(card)

def deal(numOfCards, drawPile, hand):
  for _ in range(numOfCards):
    cardBeingDrawn = drawPile.pop(0)
    hand.append(cardBeingDrawn)
  return drawPile, hand

deck = [
  "card1",
  "card2",
  "card3",
  "card4",
  "card5",
  "card6",
  "card7",
  "card8"
]

drawPile = deck
hand = []

drawPile, hand = deal(3, drawPile, hand)

print("draw pile after dealing:")
display(drawPile)

print("\nhand after dealing:")
display(hand)