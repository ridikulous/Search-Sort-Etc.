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
    self.player = []
    self.dealer = []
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

  def draw(self):

    if len(self.array) > 0:
      y = self.array[0]
      self.array.remove(y)
      return y
    return None
playermoney=100
dealermoney=100
turn=0
deck=Deck()
playerblank=[]
dealerblank=[]
t=0
deck.shuffle()
betting=input("betting amount")
while(playermoney>0 and dealermoney>0):

  if turn==0:
    
    playerblank.append(deck.draw().number)
    print("The player chose the numbers:")
    for i in range (len(playerblank)):
      print(f"{playerblank[i]} ", end="")
      t+=playerblank[i]
    print()
    again=input("Would you like to draw again? (y/n)")
    if (again=="y" or again=="yes"):
      turn=0
    else:
      t=0
      
      print(f'the sum of the numbers was {t}')
      if t>21:
        print("youbusted")
        playermoney-=int(betting)
        turn=1
        playerblank=[]
      turn=1
      playerblank=[]
  else:
    k=0
    dealerblank.append(deck.draw().number)
    for i in range (len(dealerblank)):
      print(f"{dealerblank[i]} ", end="")
    k+=dealerblank[i]
    if k>=17:
      if k>t:
        print("dealer won")
        playermoney-=int(betting)
        turn=0
      else:
        print("player won")
        dealermoney-=int(betting)
        turn=0
    else:
      turn=1
