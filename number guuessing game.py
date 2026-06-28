secret=7
guess=int (input("guess the  number:"))
if guess==secret:
    print("congratlation")
elif guess<secret:
    print("too low")
else:
    print("too high")