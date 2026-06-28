## 1_ import the tandam module
import random
## 2_cerate subject
subject=[
"sharukh khan",
"virat kholi",
"nirmala sitharaman",
" a group of monkeys",
"prime minister modi",
"auto rickshaw drive from delhi"
]
action=[
    "launshes",
    "cancels",
    "dances with",
    "eats",
    "declares war on",
    "orders",
    "celebrates"
]
place_or_thing=[
    "at red fort",
    "in mumbai local tran",
    "a big ploction in delhi",
    "a plate samosa",
    "tajmahal in aghara",
    "inside parliment",
    "a patna is big city"
]
## 3 start the headline generation loop
while True:
    subject_item=random.choice(subject)
    action_item=random.choice(action)
    place_item=random.choice(place_or_thing)

    headline=f"Breaking News:{subject_item}{action_item}{place_item}"
    print("\n"+ headline)
    user_input = input("\nDo you want another headline? (yes/no): ").strip().lower()

    if user_input == "no":
        break

print("\nThanks for using the fake news headline generator!")

