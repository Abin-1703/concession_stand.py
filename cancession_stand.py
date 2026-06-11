menu={"pizza":3.00,
      "machos":5.0,
      "fries":4.50,
      "chips":2.50,
      "soda":5.0,
      "pretzel":1.0,
      "lemonade":3.0,
}
cart=[]
total=0
print("---------Menu------------")
for key,value in menu.items():
    print(f"{key:10}: ${value:.2f}")
print("---------Menu------------")

while True:
    food=input("Enter food name (q for quit): ").lower()
    if food=="q":
        break
    elif menu.get(food) is not None:
        cart.append(food)
print("---------YOUR ORDER------------")
for food in cart:
    total+=menu.get(food)
    print(food,end=" ")
print()
print(f"Total is ${total:.2f}",end=" ")