import random
from art import *
from game_data import *

game_over = False
score = 0
placeholder = ""
person_a = random.choice(data)

while not game_over:
    print(logo)
    print(f"Current score: ", score)
    person_b = random.choice(data)
    print(f"Compare A: {person_a['name']}, a {person_a['description']} from {person_a['country']}")
    print(vs)
    print(f"Against B: {person_b['name']}, a {person_b['description']} from {person_b['country']}")

    guess = input("Who has more followers. Type 'A' or 'B':").upper()
    if guess == "A":
        if person_a['follower_count'] > person_b['follower_count']:
            score += 1
            print(f"You are correct. Score: {score} ")
            game_over = False
            placeholder = person_b
            person_a = placeholder
            person_b = random.choice(data)
            print("\n" * 100)
        elif person_a['follower_count'] < person_b['follower_count']:
            print(f"You are wrong. Final Score: {score} ")
            game_over = True

    if guess == "B":
        if person_a['follower_count'] > person_b['follower_count']:
            print(f"You are wrong. Final Score: {score} ")
            game_over = True
        if person_a['follower_count'] < person_b['follower_count']:
            score += 1
            print(f"You are correct. Score: {score} ")
            game_over = False
            placeholder = person_b
            person_a = placeholder
            person_b = random.choice(data)
            print("\n" * 100)






