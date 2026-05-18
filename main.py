# TODO-1: Ask the user for input
# TODO-2: Save data into dictionary {name: price}
# TODO-3: Whether if new bids need to be added
# TODO-4: Compare bids in dictionary

import art
print(art.logo)

def find_highest_bidder(bid_war):
    bid_2 = 0
    winner = ""

    for key in bid_war:
        if bid_war[key] > bid_2:
            bid_2 = bid_war[key]
            winner = key

    print(f"The winner of bidding is: {winner} with a bid amount of: {bid_2}")

bid_war = {}
bidding = False

while not bidding:
    name = input("Enter your name:\n")
    bid = int(input("Enter your bid amount:\n₹"))
    bid_war[name] = bid
    new_bid = input("Is there any other bidder? Type 'yes or 'no':\n")
    if new_bid == "yes":
        print("\n" * 100)
    else:
        bidding = True
        print("Bidding process is completed!")
        find_highest_bidder(bid_war)

