import random

class Player:
  def __init__(self, input_name):
    self.name = input_name
    self.hand = []
    self.score = 0
    self.is_busted = False
    self.is_standing = False

  def hit(self):
    decision = input(f"{self.name}, do you want to hit or stand? (h/s): ").lower()
    if decision == "h":
      self.draw_card()
      current_score = self.calculate_score()
      print(f"Your current score is: {current_score}")
      if current_score > 21:
        self.is_busted = True
    elif decision == "s":
      self.is_standing = True
      

  def calculate_score(self):
    self.score = 0
    for card in self.hand:
      if type(card) == int:
        self.score += card
      elif card in ['J', 'Q', 'K']:
        self.score += 10
      elif card == 'A':
        if self.score + 11 > 21:
          self.score += 1
        else:
          self.score += 11
    return self.score
  
  def draw_card(self):
    card_index = random.randint(0, len(available_cards) - 1)
    self.hand.append(available_cards[card_index])
    available_cards.pop(card_index)
    print(f"{self.name} drew a {self.hand[-1]}")


class Dealer:
  def __init__(self):
    self.name = "Dealer"
    self.hand = []
    self.score = 0
    self.is_busted = False

  def initial_deal(self, player):
    self.draw_card()
    player.draw_card()
    player.draw_card()

  def draw_card(self):
    card_index = random.randint(0, len(available_cards) - 1)
    self.hand.append(available_cards[card_index])
    available_cards.pop(card_index)
    print(f"{self.name} drew a {self.hand[-1]}")
    
  
  def calculate_score(self):
    self.score = 0
    for card in self.hand:
      if type(card) == int:
        self.score += card
      elif card in ['J', 'Q', 'K']:
        self.score += 10
      elif card == 'A':
        if self.score + 11 > 21:
          self.score += 1
        else:
          self.score += 11
    return self.score
  

available_cards = [2, 3, 4, 5, 6, 7, 8, 9, 10, 'J', 'Q', 'K', 'A', 2, 3, 4, 5, 6, 7, 8, 9, 10, 'J', 'Q', 'K', 'A', 2, 3, 4, 5, 6, 7, 8, 9, 10, 'J', 'Q', 'K', 'A', 2, 3, 4, 5, 6, 7, 8, 9, 10, 'J', 'Q', 'K', 'A'] 

print("Welcome to Blackjack!")
name = input("Enter your name:")

player = Player(name)
dealer = Dealer()
print(f"Hello, {player.name}! Let's start the game.")
dealer.initial_deal(player)
print(f"Your current score is: {player.calculate_score()}")

while player.is_standing == False and player.is_busted == False:
  player.hit()
  print(f"Your hand: {player.hand}")

while dealer.score < 17 and player.is_busted == False:
  dealer.draw_card()
  dealer.calculate_score()
  print(f"Dealer's hand: {dealer.hand}")
  print(f"Dealer's current score is: {dealer.score}")

if dealer.score > 21:
  print(dealer.score)
  dealer.is_busted = True

def return_message(dealer_bust, player_bust, dealer_score, player_score):
  if dealer_bust == True:
    return "Dealer busted! You win!"
  elif player_bust == True:
    return "You busted! Dealer wins!"
  elif dealer_score > player_score:
    return "Dealer wins!"
  elif dealer_score < player_score:
    return "You win!"
  elif dealer_score == player_score:
    return "It's a tie!"

print(return_message(dealer.is_busted, player.is_busted, dealer.score, player.score))