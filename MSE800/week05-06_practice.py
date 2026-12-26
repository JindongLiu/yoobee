# Christmas gift budget planner
# The goal is to build a Python program that helps a shopper choose Christmas gifts and stay within their budget.

class Shopper:
    def __init__(self, name, starting_budget):
        self.name = name
        self.starting_budget = starting_budget
        self.remaining_budget = starting_budget
        self.selecting_gifts = []


class Gift:
    def __init__(self,name,price):
        self.name = name
        self.price = price

    def can_afford(self, remaining_budget):
        if remaining_budget >= self.price:
            return True
        else:
            return False
    # like tostring method,
    def __repr__(self):
        return f"{self.name} (${self.price})"
    
from hashlib import new
import json
from num2words import num2words
from collections import Counter
# count the number of gifts selected by name
def count_name(gifts): 
    counters = Counter(gift.name for gift in gifts)
    result = ", ".join(f"{num2words(count)} {name}" for name,count in counters.items())
    return result

def main():
    # Write a command-line program that loads a gift catalogue from gifts.json. 
    # The shopper enters their name and budget, 
    name = input("Enter your name: ")
    budget = int(input("Enter your budget in whole dollars in NZ: "))
    shopper = Shopper(name,budget)

    #load from json file
    gifts = json.load(open("gifts.json"))
    print("------------------------------------")
    print("Here are the gifts available: ")
    new_gift_list = []
    for index,gift in enumerate(gifts, start = 1 ):
        print(f"{index}, {gift['name']} , {gift['price']}")
        new_gift_list.append(Gift(gift['name'] , gift['price']))
    print("------------------------------------")

    # selects gifts by numbe]
    
    while True:
        gift_number = int(input("Enter the number of th gift you want to select: "))
        if gift_number != 0:
            #  if the gift fits the budget, add it to the selected gifts and subtract its price from the remaining budget.
            # If the gift costs too much or the choice is invalid, show a message and ask again.
        #  get gift object by number from gifts_lists
            if gift_number > len(new_gift_list) or gift_number < 0:
                print("Invalid gift number. Please try again.")
            else:
                gift = new_gift_list[gift_number - 1]
                if gift.can_afford(shopper.remaining_budget):
                    shopper.selecting_gifts.append(gift)
                    shopper.remaining_budget -= gift.price
                    print(f"-The {gift.name} is added, ${shopper.remaining_budget} remains.")
                else:
                    print(f"-The {gift.name} is too expensive,The choice is declined, ${shopper.remaining_budget} remains.")

        else:
        # enters 0, display the selected gifts, total spent, and remaining budget.
            print(f"\nIn conclusion:\nThe selected gifts are: {count_name(shopper.selecting_gifts)}, ${shopper.starting_budget - shopper.remaining_budget} spent, and ${shopper.remaining_budget} remains.")
            return
            

if __name__ == "__main__":
    main()