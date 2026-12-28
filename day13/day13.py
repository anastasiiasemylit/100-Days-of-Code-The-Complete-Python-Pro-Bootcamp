from art import logo
from art import vs
from game_data import data
import random

print(logo)
score_counter = 0
should_continue = True
while should_continue:
    f_compare = random.choice(data)
    s_compare = random.choice(data)
    while f_compare == s_compare:
        s_compare = random.choice(data)
    print(f"Compare A: {f_compare['name']}, a {f_compare['description']}, "
          f"from {f_compare['country']}")
    print(vs)
    print(f"Compare B: {s_compare['name']}, a {s_compare['description']}, "
          f"from {s_compare['country']}")
    compare_answer = input("Who has more followers? Type 'A' or 'B': ").upper()
    print("\n" * 40)
    print(logo)
    if (compare_answer == "A" and f_compare["follower_count"] > s_compare["follower_count"] or
            compare_answer == "B" and f_compare["follower_count"] < s_compare["follower_count"]):
        score_counter += 1
        print(f"You're right! Current score: {score_counter}.")
    else:
        print(f"Sorry, that's wrong. Final score: {score_counter}.")
        should_continue = False
