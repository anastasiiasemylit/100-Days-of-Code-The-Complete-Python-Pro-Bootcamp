bid_list = {}
should_continue = True
while should_continue:
    name = input("What is your name?: ")
    bid = int(input("What is your bid?: $"))
    bid_list[name] = bid
    restart = input("Are there any other bidders? Type 'yes or 'no': ").lower()
    if restart == 'no':
        max_name = max(bid_list, key=bid_list.get)
        max_bid = bid_list[max_name]
        print(f"The winner is {max_name} with a bid of ${max_bid}")
        should_continue = False
    elif restart == 'yes':
        print("\n"*40)