s=("Welcome to our resturant. Here's the menu:")
print(s)
food={
'pizza': 440,
'pasta': 170,
'salad': 100,
'coffee': 120,
'burger': 170
}

print("pizza:rs440\n","pasta:  rs170\n","salad:rs100\n","coffee:rs120\n","burger: rs170")
total_price=0
t=input("Enter the first time you want to eat:")
if t in food:
    total_price+=food[t]
    print(f"you choose {t} has been added to order")
else:
    print(f"{t}is not available in our resturant.plz order another item.")

another=input("any other order:(yes/no)")

if another=="yes":
    another_item=input("enter second item to eat:")
    total_price+=food[another_item]
    print(f"{another_item} has been added")
else:
    print(f"{another_item} is not avaiable in our list")

print(f"\nTotal bill amount is: Rs{total_price}")




    

