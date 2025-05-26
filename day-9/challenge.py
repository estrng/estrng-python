# [] Show greetings
# [] Ask for name
# [] Ask the bid
# [] Ask for more bids (yes or no)
#     [] If yes, repeat the bid process
#     [] If no, show the result of the bids

# Algorithm:
# [] create an empty dictionary to store bids
# process 1
# [] loop through the bids get the highest amount.
# [] show the result.
from os import system

bids = {}


def get_bids():
    while True:
        if len(bids) != 0:
            system("clear")

        name = input("Enter your name: ")
        bid = float(input("Enter your bid amount: $"))
        bids[name] = bid

        more_bids = input("Do you want to add another bid? (yes/no): ").strip().lower()
        if more_bids != "yes":
            find_highest_bid()
            break


def find_highest_bid():
    system("clear")
    highest_bidder = max(bids, key=lambda name: bids[name])
    highest_bid = bids[highest_bidder]
    print(f"The highest bid is from {highest_bidder} with a bid of ${highest_bid:.2f}.")


if __name__ == "__main__":
    print("Welcome to the bidding system!")
    get_bids()
    print("Thank you for participating in the bidding process!")
