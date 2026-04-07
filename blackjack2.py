import random
import time

deck = [("A ♦", 11),
        ("2 ♦", 2),
        ("3 ♦", 3),
        ("4 ♦", 4),
        ("5 ♦", 5),
        ("6 ♦", 6),
        ("7 ♦", 7),
        ("8 ♦", 8),
        ("9 ♦", 9),
        ("10 ♦", 10),
        ("J ♦", 10),
        ("Q ♦", 10),
        ("K ♦", 10),
        ("A ♠", 11),
        ("2 ♠", 2),
        ("3 ♠", 3),
        ("4 ♠", 4),
        ("5 ♠", 5),
        ("6 ♠", 6),
        ("7 ♠", 7),
        ("8 ♠", 8),
        ("9 ♠", 9),
        ("10 ♠", 10),
        ("J ♠", 10),
        ("Q ♠", 10),
        ("K ♠", 10),
        ("A ♥", 11),
        ("2 ♥", 2),
        ("3 ♥", 3),
        ("4 ♥", 4),
        ("5 ♥", 5),
        ("6 ♥", 6),
        ("7 ♥", 7),
        ("8 ♥", 8),
        ("9 ♥", 9),
        ("10 ♥", 10),
        ("J ♥", 10),
        ("Q ♥", 10),
        ("K ♥", 10),
        ("A ♣", 11),
        ("2 ♣", 2),
        ("3 ♣", 3),
        ("4 ♣", 4),
        ("5 ♣", 5),
        ("6 ♣", 6),
        ("7 ♣", 7),
        ("8 ♣", 8),
        ("9 ♣", 9),
        ("10 ♣", 10),
        ("J ♣", 10),
        ("Q ♣", 10),
        ("K ♣", 10)
]

def rand_card(deck):
    i = random.randint(0, len(deck)-1)
    new_card = deck[i]
    deck.remove(new_card)
    return new_card

def hand_value(hand):
    value = 0
    for card in hand:
        value += card[1]
    return value

def deal(deck, player_hand, dealer_hand):
    delay = 1
    new_card = rand_card(deck)
    player_hand.append(new_card)
    print("Player receives... ", new_card)
    time.sleep(delay)
    new_card = rand_card(deck)
    dealer_hand.append(new_card)
    print("Dealer receives... ", new_card)
    time.sleep(delay)
    new_card = rand_card(deck)
    player_hand.append(new_card)
    print("Player receives... ", new_card)
    time.sleep(delay)
    new_card = rand_card(deck)
    dealer_hand.append(new_card)
    print("Dealer receives... ", "?")
    time.sleep(delay)
    print("--------Player's hand: ", player_hand, "--------Dealer's hand: ", dealer_hand[0], "[?]--------")

    return deck, player_hand, dealer_hand

def hit(game_deck,player_hand):
    keep_hitting = True
    while keep_hitting ==True:
        new_card = rand_card(game_deck)
        player_hand.append(new_card)
        print("Player receives... ", new_card)
        print("Player's hand: ", player_hand)
        print("Would you like to hit or stand (h/s)?")
        while True:
            try:
                choice = input().lower()
                if choice == "h":
                    break
                elif choice == "s":
                    keep_hitting = False
                    break
                else:
                    print("Please enter a valid choice (h/s)")
            except ValueError:
                print("Please enter a valid choice (h/s)")
        #hit player
        #ask h or s again
        #if h let while continue
        #if s, keep_hitting = False



def dealer_hit(deck, dealer_hand):
    while hand_value(dealer_hand) < 17:
        new_card = rand_card(deck)
        dealer_hand.append(new_card)
        print("Dealer receives... ", new_card)
        print("Dealer's hand: ", dealer_hand)
        time.sleep(1)

def final_compare(player_hand, dealer_hand):
    player_value = hand_value(player_hand)
    dealer_value = hand_value(dealer_hand)
    if player_value > dealer_value:
        print("player wins!")
    elif player_value < dealer_value:
        print("dealer wins!")
    else:
        print("It's a tie!")

def main():
    game_deck = []
    player_hand = []
    dealer_hand = []
    print("Welcome to Blackjack")
    print("How many decks would you like to play with? (1-8)")
    while True:
        try:
            num_decks = int(input())
            if num_decks < 1 or num_decks > 8:
                print("Please enter a valid number of decks (1-8)")
            else:
                break
        except ValueError:
            print("Please enter a valid integer.")
    pass
    print("You have chosen to play with ", num_decks, " decks.")
    for i in range(num_decks):
        game_deck = game_deck + deck
        i += 1
    num_cards = len(game_deck)
    print("The game will be played with ", num_cards, " cards.")
        
    print("Dealing cards...")
    deck_and_hands = deal(game_deck, player_hand, dealer_hand)


    print("Would you like to hit or stand? (h/s)")
    while True:
        try:
            choice = input().lower()
            if choice == "h":
                hit(game_deck, player_hand)
            elif choice == "s":
                print("You chose to stand. Dealer's turn.")
                break
            else:
                print("Please enter a valid choice (h/s)")
        except ValueError:
            print("Please enter a valid choice (h/s)")
    print("Dealer reveals hidden card... ", dealer_hand[1])
    print("Dealer's hand: ", dealer_hand)
    dealer_hit(game_deck, dealer_hand)
    final_compare(player_hand, dealer_hand)



main()