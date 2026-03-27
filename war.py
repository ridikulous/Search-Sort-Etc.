
import random
from random import randint

class Card():
  def __init__(self, number, suit):
    self.number = number
    self.suit = suit
  
  def toString(self):
    if self.number == 1:
      numnum = "ace"
    elif self.number == 13:
      numnum = "king"
    elif self.number == 12:
      numnum = "queen"
    elif self.number == 11:
      numnum = "jack"
    else:
      numnum = self.number
    return f'{numnum} of {self.suit}s'

class Deck():
  def __init__(self):
    self.array = []
    self.player1 = []
    self.player2 = []
    self.tiebreak = []
    for i in range(1, 14):
      self.array.append(Card(i, "spade"))
      self.array.append(Card(i, "diamond"))
      self.array.append(Card(i, "heart"))
      self.array.append(Card(i, "club"))
  
  def get(self):
    print()
    for i in range(0, len(self.array) - 1):
      print(f'{self.array[i].toString()}, ', end='')
    print(self.array[len(self.array) - 1].toString())
    print()

  def shuffle(self):
    for i in range(0, 51):
      numc = randint(0, 51)
      numb= randint(0, 51)
      y = self.array[numc]
      self.array[numc] = self.array[numb]
      self.array[numb] = y
  
  def draw(self, player):
    if player == 1:
      if len(self.player1) > 0:
        y = self.player1[0]
        self.player1.remove(y)
        return y
    else:
      if len(self.player2) > 0:
        y = self.player2[0]
        self.player2.remove(y)
        return y
    return None
  
  def divide(self):
    a=0
    b=0
    for i in range(0, 26):
      self.player1.append(self.array[i])
      a+=self.array[i].number
    for f in range(26, 52):
      self.player2.append(self.array[f])
      b+=self.array[i].number
    print(a)
    print(b)
  def war(self, cards_in_play):
    print("WAR!")
    war_cards = []

    for i in range(4):
      card1 = self.draw(1)
      card2 = self.draw(2)
      if card1 is None or card2 is None:
        print("Not enough cards for war!")
        if (len(self.player1)>len(self.player2)):
          print("Player 1 cards remaining: 52\n Player 2 cards remaining: 0")
        else:
          print("Player 1 cards remaining: 0\n Player 2 cards remaining: 52")
      war_cards.extend([card1, card2])
    if len(self.player1)!=52 and war_cards[-1] and war_cards[-2]:
      print(f"Player 1 war card: {war_cards[-2].toString()}")
      print(f"Player 2 war card: {war_cards[-1].toString()}")
    else:
      print("Game over!")
      return
    all_cards = cards_in_play + war_cards
    
    if war_cards[-2].number > war_cards[-1].number or (war_cards[-2].number == 1 and war_cards[-1].number != 1):
      print("Player 1 wins the war!")
      self.player1.extend(all_cards)
    elif war_cards[-1].number > war_cards[-2].number or (war_cards[-1].number == 1 and war_cards[-2].number != 1):
      print("Player 2 wins the war!")
      self.player2.extend(all_cards)
    else:
      return self.war(all_cards)
    
    return []

deck = Deck()
n=0
deck.shuffle()
deck.get()
deck.divide()
k=0
# while n==0:
#   if k<10000:
#     k+=1
#     if len(deck.player1) == 0:
#       print("Player 2 wins the game!")
#       n+=1
#     elif len(deck.player2) == 0:
#       print("Player 1 wins the game!")
#       n+=1
#     else:
#       choice1 = deck.draw(1)
#       choice2 = deck.draw(2)
      
#       if choice1 is None or choice2 is None:
#         print("Game over - not enough cards!")
#         n+=1
#       else:
#         print(f'Player 1 chose {choice1.toString()}. Player 2 chose {choice2.toString()}.')
        
#         cards_in_play = [choice1, choice2]
      
#       if choice1.number > choice2.number or (choice1.number == 1 and choice2.number !=1):
#         print(f'Player 1 won!')
#         deck.player1+=cards_in_play
#       elif choice2.number > choice1.number or (choice2.number == 1 and choice1.number !=1):
#         print(f'Player 2 won!')
#         deck.player2+=cards_in_play
#       else:
#         deck.war(cards_in_play)
#       if len(deck.player2)==0:
#         print(f"Player 1 cards remaining: 52")
#         print(f"Player 2 cards remaining: 0")
#         n+=1
#       else:
#         print(f"Player 1 cards remaining: {len(deck.player1)}")
#         print(f"Player 2 cards remaining: {len(deck.player2)}")
#   else:
#     n+=1
      
      
    


